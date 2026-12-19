"""普通 / 灵摆卡图：按卡框实装插图区编辑，再写回卡图存储纹理。

游戏里卡图资源都在 ``Card/Images/Illust/tcg/<卡号>``：

* 普通卡是方图（通常是 512×512），卡框实际露出的插图区约 529×529；
* 灵摆卡是 1:2 的竖图（通常是 512×1024），RawImage 把整张纹理映射到卡面上，
  卡框实际露出的插图区只占其中一段（约 605×452，位置在卡面上方）。

编辑器的做法与 ``MD-Card-Mod-Tool`` 一致：
* 在卡框图里找到最大的透明插图区（按卡框模板实时测量），编辑器以这块区域构图；
* 图片可以自由拖动、缩放，也可以选择“铺满画框”或“显示整图”；
* 普通卡把构图结果缩回存储纹理；灵摆卡按游戏 ``CardPicture`` 的 UV 映射写回 1:2 存储纹理，
  其余区域留透明，由卡框遮住；
* 只按当前存储纹理的形状（正方图 / 1:2 竖图）判断类型，允许更高分辨率；
* 已经登记成超框的卡不走这条路；同一张卡已有本工具的改写时先复原。

写入仍走 Tx：原 bundle 进 baseline，复原时写回原版；游戏本体里的初始卡图
（StreamingAssets）不会被动，只在当前账号缓存里新建一份。
"""
import logging
from collections import deque
from pathlib import Path

from PIL import Image

from mdstudio import runtime
from mdstudio.core.crc import get_crc
from mdstudio.errors import MDStudioError
from mdstudio.i18n import tr
from mdstudio.ops.tx import Tx, undo_ids

log = logging.getLogger("mdstudio")

OP = "normalart.set"
OPS = (OP,)
KIND_NORMAL = "normal"
KIND_PENDULUM = "pendulum"
KIND_OTHER = "other"
MIN_OVERLAP = 28.0
CARD_W = 704
CARD_H = 1024

# 游戏 CardPicture prefab 的 704×1024 卡片坐标系（从 PC prefab 读出）：
# 灵摆 RawImage 把整张 1:2 纹理映射到下面的矩形，卡框再遮住其中不显示的部分。
_CARD_REF_H = 1054.0
_CARD_REF_W = _CARD_REF_H * 590.0 / 860.0
PENDULUM_QUAD = (
    (704.0 - 622.2 * 704.0 / _CARD_REF_W) / 2.0,
    512.0 + (62.22 - 797.64 / 2.0) * 1024.0 / _CARD_REF_H,
    622.2 * 704.0 / _CARD_REF_W,
    797.64 * 1024.0 / _CARD_REF_H,
)

# 卡框模板读不到时的兜底（按实际测量值，正常不会走到）。
_FALLBACK_WINDOWS = {
    KIND_NORMAL: (88.0, 190.0, 529.0, 529.0),
    KIND_PENDULUM: (50.0, 185.0, 605.0, 452.0),
}


def _records(ctx, card: int):
    return ctx.journal.for_card(int(card), OPS)


def has_ours(ctx, card: int) -> bool:
    return bool(_records(ctx, card))


def ours(ctx) -> set:
    return {int(r.card) for r in ctx.journal.load() if r.card and r.op in OPS}


def shape_kind(width: int, height: int) -> str:
    """按卡图存储契约判断类型：方图=普通，1:2=灵摆，其余不支持。"""
    if width <= 0 or height <= 0:
        return KIND_OTHER
    if width == height:
        return KIND_NORMAL
    if width * 2 == height:
        return KIND_PENDULUM
    return KIND_OTHER


def storage_window(width: int, height: int,
                   art_window: tuple[float, float, float, float]) -> tuple[float, float, float, float]:
    """灵摆 704×1024 卡片坐标里的插图区 → 存储纹理像素坐标。"""
    qx, qy, qw, qh = PENDULUM_QUAD
    ax, ay, aw, ah = art_window
    return ((ax - qx) * width / qw,
            (ay - qy) * height / qh,
            aw * width / qw,
            ah * height / qh)


def _window_box(width: int, height: int,
                art_window: tuple[float, float, float, float]) -> tuple[int, int, int, int]:
    x, y, w, h = storage_window(width, height, art_window)
    left = max(0, int(round(x)))
    top = max(0, int(round(y)))
    right = min(width, left + max(1, int(round(w))))
    bottom = min(height, top + max(1, int(round(h))))
    return left, top, max(1, right - left), max(1, bottom - top)


# ------------------------------------------------------------------ 卡框与插图区
_FRAME_CACHE: dict[int, tuple[float, float, float, float]] = {}
_FRAME_OPTIONS_CACHE: dict[str, list] = {}
_KIND_WINDOW_CACHE: dict[str, tuple[float, float, float, float]] = {}


def _frame_path(frame_id: int) -> Path:
    from mdstudio.ops import overframe as OF

    return OF.frame_path(int(frame_id), OF.EFFECT_KEEP)


def _find_art_window(path: Path) -> tuple[float, float, float, float]:
    """在卡框模板里找最大的连续透明区域，作为实装插图区。"""
    with Image.open(path) as raw:
        img = raw.convert("RGBA")
        width, height = img.size
        alpha = img.getchannel("A").tobytes()

    visited = bytearray(width * height)

    def flood(sx: int, sy: int):
        q = deque([(sx, sy)])
        visited[sy * width + sx] = 1
        area = 0
        min_x = max_x = sx
        min_y = max_y = sy
        while q:
            x, y = q.popleft()
            area += 1
            if x < min_x:
                min_x = x
            if x > max_x:
                max_x = x
            if y < min_y:
                min_y = y
            if y > max_y:
                max_y = y
            for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if 0 <= nx < width and 0 <= ny < height:
                    idx = ny * width + nx
                    if not visited[idx] and alpha[idx] <= 128:
                        visited[idx] = 1
                        q.append((nx, ny))
        return area, min_x, min_y, max_x - min_x + 1, max_y - min_y + 1

    cx, cy = width // 2, height // 2
    if alpha[cy * width + cx] <= 128:
        best = flood(cx, cy)
    else:
        best = (0, 0, 0, 0, 0)
        for y in range(height):
            for x in range(width):
                idx = y * width + x
                if not visited[idx] and alpha[idx] <= 128:
                    comp = flood(x, y)
                    if comp[0] > best[0]:
                        best = comp
    if best[0] <= 0:
        raise MDStudioError(tr("card frame has no transparent art window: %s") % path)
    return float(best[1]), float(best[2]), float(best[3]), float(best[4])


def frame_art_window(frame_id: int) -> tuple[float, float, float, float]:
    """返回卡框模板的实装插图区 (x, y, w, h)，单位是 704×1024 卡片坐标。"""
    fid = int(frame_id)
    cached = _FRAME_CACHE.get(fid)
    if cached is not None:
        return cached
    try:
        window = _find_art_window(_frame_path(fid))
    except Exception:
        kind = KIND_PENDULUM if _is_pendulum_frame(fid) else KIND_NORMAL
        window = _FALLBACK_WINDOWS[kind]
    _FRAME_CACHE[fid] = window
    return window


def _is_pendulum_frame(frame_id: int) -> bool:
    try:
        from mdstudio.ops import overframe as OF

        return int(frame_id) in set(OF.PENDULUM)
    except Exception:
        return False


def _compatible_ids(kind: str) -> list:
    try:
        from mdstudio.ops import overframe as OF

        pend = set(OF.PENDULUM)
        all_ids = list(OF.frames())
        if kind == KIND_PENDULUM:
            return [i for i in all_ids if i in pend]
        if kind == KIND_NORMAL:
            return [i for i in all_ids if i not in pend]
    except Exception:
        pass
    return []


def _kind_window(kind: str, ids: list) -> tuple[float, float, float, float]:
    """同形状的卡框模板插图像素区一致；每组卡框只测一次，避免首次切换卡时逐框 BFS。"""
    cached = _KIND_WINDOW_CACHE.get(kind)
    if cached is not None:
        return cached
    window = frame_art_window(ids[0]) if ids else _FALLBACK_WINDOWS.get(
        kind, _FALLBACK_WINDOWS[KIND_NORMAL])
    _KIND_WINDOW_CACHE[kind] = window
    return window


def frame_options(kind: str) -> list:
    """某类存储纹理兼容的预览卡框列表。"""
    cached = _FRAME_OPTIONS_CACHE.get(kind)
    if cached is not None:
        return cached
    try:
        from mdstudio.ops import overframe as OF

        ids = _compatible_ids(kind)
        window = _kind_window(kind, ids)
        out = []
        for fid in ids:
            try:
                path = _frame_path(fid)
            except Exception:
                continue
            out.append({
                "id": int(fid),
                "name": OF.frame_name(fid),
                "path": str(path),
                "art_window": list(window),
            })
    except Exception:
        out = []
    _FRAME_OPTIONS_CACHE[kind] = out
    return out


def _default_frame(ctx, card: int, kind: str, code=None) -> int:
    frames = frame_options(kind)
    ids = {int(f["id"]) for f in frames}
    if not ids:
        return 0
    try:
        from mdstudio.ops import overframe as OF

        if code is None:
            from mdstudio.core.cards import CardDB

            db = CardDB(ctx.game).load()
            code = db.frame_code(int(card))
        frame = int(OF.frame_of_card(int(card), int(code)))
        if frame in ids:
            return frame
    except Exception:
        pass
    fallback = 14 if kind == KIND_PENDULUM else 1
    return fallback if fallback in ids else sorted(ids)[0]


def _pick_frame(frames, requested, default_id: int) -> dict:
    if not frames:
        return {}
    if requested is not None:
        try:
            rid = int(requested)
        except (TypeError, ValueError):
            rid = None
        if rid is not None:
            for f in frames:
                if int(f["id"]) == rid:
                    return f
    for f in frames:
        if int(f["id"]) == int(default_id):
            return f
    return frames[0]


def _display_dims(art_window) -> tuple[int, int]:
    return max(1, int(round(art_window[2]))), max(1, int(round(art_window[3])))


def _preview_from_storage(img: Image.Image, kind: str, art_window) -> Image.Image:
    """存储纹理 → 游戏里卡框实际露出的插图区。"""
    img = img.convert("RGBA")
    dw, dh = _display_dims(art_window)
    if kind != KIND_PENDULUM:
        return img.resize((dw, dh), Image.LANCZOS)
    x, y, w, h = _window_box(*img.size, art_window)
    return img.crop((x, y, x + w, y + h)).resize((dw, dh), Image.LANCZOS)


def _render_storage(source: Image.Image, target_w: int, target_h: int,
                    center_x: float, center_y: float,
                    scale_x: float, scale_y: float) -> Image.Image:
    """把源图按目标像素尺度画到透明存储纹理上。"""
    dw = max(1, int(round(source.width * scale_x)))
    dh = max(1, int(round(source.height * scale_y)))
    piece = source if source.size == (dw, dh) else source.resize((dw, dh), Image.LANCZOS)
    canvas = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    x = int(round(center_x - dw / 2.0))
    y = int(round(center_y - dh / 2.0))
    canvas.paste(piece, (x, y), piece)
    return canvas


def _clamp_offsets(img_w: float, img_h: float, art_w: float, art_h: float,
                   offset_x: float, offset_y: float) -> tuple[float, float]:
    """与参考编辑器一致：至少让 28px 的画面留在插图区里。"""
    ox = min(MIN_OVERLAP, max(0.0, img_w / 2.0))
    oy = min(MIN_OVERLAP, max(0.0, img_h / 2.0))
    max_x = max(0.0, (art_w + img_w) / 2.0 - ox)
    max_y = max(0.0, (art_h + img_h) / 2.0 - oy)
    return (max(-max_x, min(max_x, float(offset_x))),
            max(-max_y, min(max_y, float(offset_y))))


def compose_storage(source: Image.Image, kind: str,
                    target_size: tuple[int, int], art_window,
                    image_scale: float, offset_x: float = 0.0,
                    offset_y: float = 0.0):
    """把源图按编辑器构图写进存储纹理；返回 (存储纹理, 实际偏移 X, 实际偏移 Y)。"""
    if image_scale <= 0:
        raise MDStudioError(tr("image scale must be greater than 0"))
    source = source.convert("RGBA")
    aw, ah = float(art_window[2]), float(art_window[3])
    offset_x, offset_y = _clamp_offsets(
        source.width * image_scale, source.height * image_scale, aw, ah, offset_x, offset_y)
    target_w, target_h = int(target_size[0]), int(target_size[1])

    if kind == KIND_NORMAL:
        sx = target_w / aw
        sy = target_h / ah
        storage = _render_storage(
            source, target_w, target_h,
            center_x=(aw / 2.0 + offset_x) * sx,
            center_y=(ah / 2.0 + offset_y) * sy,
            scale_x=image_scale * sx,
            scale_y=image_scale * sy,
        )
    elif kind == KIND_PENDULUM:
        qx, qy, qw, qh = PENDULUM_QUAD
        sx = target_w / qw
        sy = target_h / qh
        ax, ay = float(art_window[0]), float(art_window[1])
        storage = _render_storage(
            source, target_w, target_h,
            center_x=(ax + aw / 2.0 + offset_x - qx) * sx,
            center_y=(ay + ah / 2.0 + offset_y - qy) * sy,
            scale_x=image_scale * sx,
            scale_y=image_scale * sy,
        )
    else:
        raise MDStudioError(tr("card art is neither square nor 1:2 (%sx%s)")
                            % (target_w, target_h))
    return storage, offset_x, offset_y


def _scratch_path(ctx, card: int) -> Path:
    d = runtime.data_dir() / "normalart"
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{int(card)}_game.png"


def status(ctx, card: int, frame=None, code=None) -> dict:
    """这张卡的卡图状况、可预览卡框和当前帧的实装插图区。"""
    from mdstudio.ops import overframe as OF

    card = int(card)
    img, meta = OF.read_illust(ctx, card)
    if img is None:
        return {"exists": False, "error": meta.get("error"),
                "ours": has_ours(ctx, card)}

    try:
        registered = card in OF.gate_registered(ctx)
    except MDStudioError:
        registered = False

    ours_here = has_ours(ctx, card)
    w, h = int(meta.get("width") or img.width), int(meta.get("height") or img.height)
    kind = shape_kind(w, h)
    supported = kind in (KIND_NORMAL, KIND_PENDULUM)
    is_overframe = bool(meta.get("overframe"))
    eligible = supported and not registered and not ours_here and not is_overframe

    frames = frame_options(kind) if supported else []
    default_id = _default_frame(ctx, card, kind, code) if supported else 0
    picked = _pick_frame(frames, frame, default_id)
    if picked:
        art_window = tuple(float(v) for v in picked["art_window"])
        display_w, display_h = _display_dims(art_window)
    else:
        art_window = (0.0, 0.0, float(CARD_W), float(CARD_H))
        display_w, display_h = CARD_W, CARD_H

    if ours_here:
        reason = tr("this card already has normal card art from this tool; restore it first")
    elif registered or is_overframe:
        reason = tr("this card is registered as over-frame card art; use the over-frame page")
    elif not supported:
        reason = tr("this card art is neither square nor 1:2 (%sx%s)") % (w, h)
    else:
        reason = ""

    path = ""
    try:
        out = _scratch_path(ctx, card)
        if picked:
            _preview_from_storage(img, kind, art_window).save(out)
        else:
            img.save(out)
        path = str(out)
    except OSError:
        pass

    return {
        "exists": True,
        "path": path,
        "native": bool(meta.get("native")),
        "width": w,
        "height": h,
        "storage_width": w,
        "storage_height": h,
        "display_width": display_w,
        "display_height": display_h,
        "kind": kind,
        "normal": kind == KIND_NORMAL,
        "overframe": is_overframe,
        "registered": registered,
        "ours": ours_here,
        "eligible": eligible,
        "reason": reason,
        "frame": int(picked["id"]) if picked else None,
        "frame_name": picked.get("name", "") if picked else "",
        "frame_path": picked.get("path", "") if picked else "",
        "art_window": list(art_window),
        "frames": frames,
    }


def apply(ctx, card: int, image, frame=None, image_scale=None,
          offset_x: float = 0.0, offset_y: float = 0.0, code=None):
    """按卡框实装插图区构图，再写回普通或灵摆卡图的存储纹理。"""
    from mdstudio.ops import overframe as OF

    card = int(card)
    if has_ours(ctx, card):
        raise MDStudioError(tr("card %s already has normal card art from this tool. Restore it first.") % card)

    try:
        registered = card in OF.gate_registered(ctx)
    except MDStudioError:
        registered = False
    if registered or card in OF.ours(ctx):
        raise MDStudioError(tr("card %s is over-frame card art; use the over-frame page instead") % card)

    src, native = OF.find_illust(ctx, card)
    if not src:
        raise MDStudioError(tr("card %s has no artwork on disk") % card)

    cur, meta = OF.read_illust(ctx, card)
    if cur is None:
        raise MDStudioError(meta.get("error") or tr("card %s has no artwork") % card)
    kind = shape_kind(*cur.size)
    if kind not in (KIND_NORMAL, KIND_PENDULUM) or meta.get("overframe"):
        raise MDStudioError(tr("card %s art is neither square nor 1:2 (%sx%s)")
                           % (card, cur.width, cur.height))

    frames = frame_options(kind)
    default_id = _default_frame(ctx, card, kind, code)
    picked = _pick_frame(frames, frame, default_id)
    if not picked:
        raise MDStudioError(tr("no compatible card frame for this artwork"))
    art_window = tuple(float(v) for v in picked["art_window"])
    display_w, display_h = _display_dims(art_window)

    with Image.open(image) as im:
        source = im.convert("RGBA")

    if image_scale is None:
        image_scale = max(display_w / max(source.width, 1), display_h / max(source.height, 1))
    image_scale = float(image_scale)
    if image_scale <= 0:
        raise MDStudioError(tr("image scale must be greater than 0"))

    storage, offset_x, offset_y = compose_storage(
        source, kind, (cur.width, cur.height), art_window, image_scale, offset_x, offset_y)

    tx = Tx(ctx, OP, card)
    h = get_crc(OF.illust_logical(card))
    tx.put_file(h, OF._replace_illust(src.read_bytes(), storage))
    tx.rec.meta = {
        "source": str(image),
        "kind": kind,
        "native_source": bool(native),
        "display_width": display_w, "display_height": display_h,
        "storage_width": cur.width, "storage_height": cur.height,
        "frame": int(picked["id"]),
        "image_scale": round(image_scale, 6),
        "offset_x": round(float(offset_x), 3),
        "offset_y": round(float(offset_y), 3),
    }
    tx.commit()
    return {"path": str(ctx.game.path_for(h)),
            "native_source": bool(native),
            "width": cur.width, "height": cur.height,
            "display_width": display_w, "display_height": display_h,
            "kind": kind, "frame": int(picked["id"])}


def remove(ctx, card: int):
    """撤掉这张卡的普通/灵摆卡图，回到本工具动手前的样子。"""
    card = int(card)
    recs = _records(ctx, card)
    if not recs:
        raise MDStudioError(tr("card %s has no normal card art from this tool") % card)
    undo_ids(ctx, {r.id for r in recs})
    return {"restored": True}
