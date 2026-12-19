"""普通 / 灵摆卡图：按游戏实装插图区编辑，再写回卡图存储纹理。

游戏里卡图资源都在 ``Card/Images/Illust/tcg/<卡号>``：

* 普通卡是方图（通常是 512×512），游戏把它当作正方形插图显示；
* 灵摆卡是 1:2 的竖图（通常是 512×1024），但 RawImage 把整张纹理映射到卡面上，
  卡框实际露出的插图区只占其中一段（约 605×452 的卡片坐标，对应显示区 512×383）。
  所以不能把图片直接铺满 512×1024——那样在游戏里只会看到一小块、或者被拉变形。

这里按 ``MD-Card-Mod-Tool`` 的存储契约处理：
* 方图：显示区 == 存储纹理，直接输出目标尺寸；
* 1:2 图：编辑器用卡框露出的显示区（512×383 等），写入时把它映射回存储纹理里
  对应的一段（StoredArtWindow），其余部分留透明，由卡框遮住；
* 只接受当前纹理本身是正方形或 1:2 的插图（允许更高分辨率），不按 512/1024 写死；
* 已经登记成超框的卡不走这条路；同一张卡已有本工具的改写时先复原。

写入仍走 Tx：原 bundle 进 baseline，复原时写回原版；游戏本体里的初始卡图
（StreamingAssets）不会被动，只在当前账号缓存里新建一份。
"""
import logging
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

# 灵摆卡框模板里最大的连续透明区域（50,185 到 654,636），六种灵摆卡框一致。
# 这是 704×1024 卡片坐标下的实装插图区。
PENDULUM_ART_WINDOW = (50.0, 185.0, 605.0, 452.0)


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


def display_size(kind: str, width: int, height: int) -> tuple[int, int]:
    """编辑器里实际显示的插图区尺寸。

    灵摆卡的显示区只取卡框露出的那一段，不是整张 1:2 存储纹理。
    """
    if kind == KIND_PENDULUM:
        _, _, aw, ah = PENDULUM_ART_WINDOW
        return int(width), max(1, int(round(width * ah / aw)))
    return int(width), int(height)


def storage_window(width: int, height: int) -> tuple[float, float, float, float]:
    """灵摆 704×1024 卡片坐标里的插图区 → 存储纹理像素坐标。"""
    qx, qy, qw, qh = PENDULUM_QUAD
    ax, ay, aw, ah = PENDULUM_ART_WINDOW
    return ((ax - qx) * width / qw,
            (ay - qy) * height / qh,
            aw * width / qw,
            ah * height / qh)


def _window_box(width: int, height: int) -> tuple[int, int, int, int]:
    x, y, w, h = storage_window(width, height)
    left = max(0, int(round(x)))
    top = max(0, int(round(y)))
    right = min(width, left + max(1, int(round(w))))
    bottom = min(height, top + max(1, int(round(h))))
    return left, top, max(1, right - left), max(1, bottom - top)


def _preview_from_storage(img: Image.Image, kind: str) -> Image.Image:
    """把当前存储纹理换成游戏里实际看到的插图区。"""
    img = img.convert("RGBA")
    if kind != KIND_PENDULUM:
        return img
    x, y, w, h = _window_box(*img.size)
    crop = img.crop((x, y, x + w, y + h))
    return crop.resize(display_size(kind, *img.size), Image.LANCZOS)


def _encode_storage(display: Image.Image, kind: str, width: int, height: int) -> Image.Image:
    """把编辑器里的显示图放回存储纹理；灵摆只写实装插图区，其余透明。"""
    display = display.convert("RGBA")
    if kind != KIND_PENDULUM:
        if display.size != (width, height):
            display = display.resize((width, height), Image.LANCZOS)
        return display

    x, y, w, h = _window_box(width, height)
    piece = display.resize((w, h), Image.LANCZOS)
    storage = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    storage.paste(piece, (x, y), piece)
    return storage


def _clamp_offsets(img_w: float, img_h: float, display_w: float, display_h: float,
                   offset_x: float, offset_y: float) -> tuple[float, float]:
    """与参考编辑器一致：至少让 28px 的画面留在画框里，避免图片被拖出视野。"""
    ox = min(MIN_OVERLAP, max(0.0, img_w / 2.0))
    oy = min(MIN_OVERLAP, max(0.0, img_h / 2.0))
    max_x = max(0.0, (display_w + img_w) / 2.0 - ox)
    max_y = max(0.0, (display_h + img_h) / 2.0 - oy)
    return (max(-max_x, min(max_x, float(offset_x))),
            max(-max_y, min(max_y, float(offset_y))))


def render_display(source: Image.Image, display_w: int, display_h: int,
                   image_scale: float, offset_x: float = 0.0,
                   offset_y: float = 0.0) -> Image.Image:
    """把源图按 image_scale（源图像素 → 显示区像素）和偏移画到透明的显示区。"""
    if image_scale <= 0:
        raise MDStudioError(tr("image scale must be greater than 0"))
    src = source.convert("RGBA")
    dw = max(1, int(round(src.width * image_scale)))
    dh = max(1, int(round(src.height * image_scale)))
    scaled = src if src.size == (dw, dh) else src.resize((dw, dh), Image.LANCZOS)
    offset_x, offset_y = _clamp_offsets(dw, dh, display_w, display_h, offset_x, offset_y)
    canvas = Image.new("RGBA", (display_w, display_h), (0, 0, 0, 0))
    x = int(round(display_w / 2.0 + offset_x - dw / 2.0))
    y = int(round(display_h / 2.0 + offset_y - dh / 2.0))
    canvas.paste(scaled, (x, y), scaled)
    return canvas


def _scratch_path(ctx, card: int) -> Path:
    d = runtime.data_dir() / "normalart"
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{int(card)}_game.png"


def status(ctx, card: int) -> dict:
    """这张卡的卡图状况。返回的 path 是游戏实装插图区的预览图。"""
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
    display_w, display_h = display_size(kind, w, h)
    is_overframe = bool(meta.get("overframe"))
    supported = kind in (KIND_NORMAL, KIND_PENDULUM)
    eligible = supported and not registered and not ours_here and not is_overframe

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
        _preview_from_storage(img, kind).save(out)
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
    }


def apply(ctx, card: int, image, image_scale=None,
          offset_x: float = 0.0, offset_y: float = 0.0):
    """把 image 按当前卡图的实装插图区构图后写进存储纹理。"""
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

    display_w, display_h = display_size(kind, *cur.size)
    with Image.open(image) as im:
        source = im.convert("RGBA")

    if image_scale is None:
        image_scale = max(display_w / max(source.width, 1), display_h / max(source.height, 1))
    image_scale = float(image_scale)
    if image_scale <= 0:
        raise MDStudioError(tr("image scale must be greater than 0"))

    display = render_display(source, display_w, display_h, image_scale, offset_x, offset_y)
    storage = _encode_storage(display, kind, *cur.size)

    tx = Tx(ctx, OP, card)
    h = get_crc(OF.illust_logical(card))
    tx.put_file(h, OF._replace_illust(src.read_bytes(), storage))
    tx.rec.meta = {
        "source": str(image),
        "kind": kind,
        "native_source": bool(native),
        "display_width": display_w, "display_height": display_h,
        "storage_width": cur.width, "storage_height": cur.height,
        "image_scale": round(image_scale, 6),
        "offset_x": round(float(offset_x), 3),
        "offset_y": round(float(offset_y), 3),
    }
    tx.commit()
    return {"path": str(ctx.game.path_for(h)),
            "native_source": bool(native),
            "width": cur.width, "height": cur.height,
            "display_width": display_w, "display_height": display_h,
            "kind": kind}


def remove(ctx, card: int):
    """撤掉这张卡的普通/灵摆卡图，回到本工具动手前的样子。"""
    card = int(card)
    recs = _records(ctx, card)
    if not recs:
        raise MDStudioError(tr("card %s has no normal card art from this tool") % card)
    undo_ids(ctx, {r.id for r in recs})
    return {"restored": True}
