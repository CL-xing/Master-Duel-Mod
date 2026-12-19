"""普通 512×512 / 灵摆 512×1024 卡图：原地替换插图，不改超框登记。

游戏里普通卡的插图资源与超框卡图是同一个 bundle：``Card/Images/Illust/tcg/<卡号>``。
普通卡是 512×512，灵摆卡是 512×1024。超框卡把它换成 704×1024（或 512×1024 满画幅）
并往 ``of_card_asset`` 写登记；普通卡图只换插图本身，登记表一行都不动。

范围：
* 普通卡只处理当前确实是 512×512 的插图，灵摆卡只处理 512×1024 的插图；
* 已经登记成超框（官方或本工具做的）的卡不走这条路，它请用「超框卡图」页；
* 同一张卡已有本工具的改写时先点「复原」才能再生成，跟超框、动画同一口径。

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
SIZE = 512
NORMAL_SIZE = (512, 512)
PENDULUM_SIZE = (512, 1024)
KIND_NORMAL = "normal"
KIND_PENDULUM = "pendulum"


def _records(ctx, card: int):
    return ctx.journal.for_card(int(card), OPS)


def has_ours(ctx, card: int) -> bool:
    return bool(_records(ctx, card))


def ours(ctx) -> set:
    return {int(r.card) for r in ctx.journal.load() if r.card and r.op in OPS}


def target_size(ctx, card: int, code=None) -> tuple[int, int]:
    """这张卡应该写多大：灵摆卡 512×1024，其余普通卡 512×512。

    ``code`` 是 CardDB.frame_code(card) 的卡框/卡种值；调用方已经读过卡数据时
    传进来，省得再开一次卡库。读不到就按普通 512×512 处理，后面尺寸校验还会拦。
    """
    if code is None:
        try:
            from mdstudio.core.cards import CardDB

            code = CardDB(ctx.game).load().frame_code(int(card))
        except Exception:
            code = -1
    try:
        from mdstudio.ops import overframe as OF

        if int(code) in OF.PENDULUM:
            return PENDULUM_SIZE
    except Exception:
        pass
    return NORMAL_SIZE


def _kind(target) -> str:
    return KIND_PENDULUM if tuple(target) == PENDULUM_SIZE else KIND_NORMAL


def fit_cover(img: Image.Image, target=(SIZE, SIZE),
              anchor_x: float = 0.5, anchor_y: float = 0.5) -> Image.Image:
    """按 cover 方式缩放到 target，再按 anchor 裁成目标尺寸。

    anchor_x / anchor_y 范围 0..1：0 取左/上，0.5 居中，1 取右/下。
    图片本来就比目标小也一样会等比放大到填满；超框部分由 anchor 决定截哪一段。
    这种裁法对 512×512 普通卡和 512×1024 灵摆卡通用。
    """
    tw, th = int(target[0]), int(target[1])
    ax = max(0.0, min(1.0, float(anchor_x)))
    ay = max(0.0, min(1.0, float(anchor_y)))
    img = img.convert("RGBA")
    if img.size == (tw, th):
        return img
    k = max(tw / max(img.width, 1), th / max(img.height, 1))
    w = max(tw, int(round(img.width * k)))
    h = max(th, int(round(img.height * k)))
    if (w, h) != img.size:
        img = img.resize((w, h), Image.LANCZOS)
    left = int(round((w - tw) * ax))
    top = int(round((h - th) * ay))
    return img.crop((left, top, left + tw, top + th))


def _scratch_path(ctx, card: int) -> Path:
    d = runtime.data_dir() / "normalart"
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{int(card)}_game.png"


def status(ctx, card: int, code=None) -> dict:
    """这张卡的卡图状况。返回的 path 是导出到缓存的当前卡图，供界面预览。"""
    from mdstudio.ops import overframe as OF

    card = int(card)
    target = target_size(ctx, card, code)
    img, meta = OF.read_illust(ctx, card)
    if img is None:
        return {"exists": False, "error": meta.get("error"),
                "ours": has_ours(ctx, card),
                "target_width": target[0], "target_height": target[1],
                "kind": _kind(target)}

    try:
        registered = card in OF.gate_registered(ctx)
    except MDStudioError:
        registered = False

    ours_here = has_ours(ctx, card)
    w, h = int(meta.get("width") or img.width), int(meta.get("height") or img.height)
    matches = (w, h) == target and not meta.get("overframe")
    eligible = matches and not registered and not ours_here
    if ours_here:
        reason = tr("this card already has normal card art from this tool; restore it first")
    elif registered:
        reason = tr("this card is registered as over-frame card art; use the over-frame page")
    elif not matches:
        reason = tr("this card is not a standard %sx%s illustration (%sx%s)") \
                 % (target[0], target[1], w, h)
    else:
        reason = ""

    path = ""
    try:
        out = _scratch_path(ctx, card)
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
        "normal": matches,
        "overframe": bool(meta.get("overframe")),
        "registered": registered,
        "ours": ours_here,
        "eligible": eligible,
        "reason": reason,
        "target_width": target[0],
        "target_height": target[1],
        "kind": _kind(target),
    }


def apply(ctx, card: int, image, code=None,
          anchor_x: float = 0.5, anchor_y: float = 0.5):
    """把 image 裁成目标尺寸（普通 512×512 / 灵摆 512×1024）并写进卡图 bundle。"""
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

    target = target_size(ctx, card, code)
    cur, meta = OF.read_illust(ctx, card)
    if cur is None:
        raise MDStudioError(meta.get("error") or tr("card %s has no artwork") % card)
    if cur.size != target or meta.get("overframe"):
        raise MDStudioError(tr("card %s is not a standard %sx%s illustration (%sx%s)")
                           % (card, target[0], target[1], cur.width, cur.height))

    with Image.open(image) as im:
        img = fit_cover(im, target, anchor_x, anchor_y)

    tx = Tx(ctx, OP, card)
    h = get_crc(OF.illust_logical(card))
    tx.put_file(h, OF._replace_illust(src.read_bytes(), img))
    tx.rec.meta = {"source": str(image), "width": target[0], "height": target[1],
                   "kind": _kind(target), "native_source": bool(native),
                   "anchor_x": round(max(0.0, min(1.0, float(anchor_x))), 4),
                   "anchor_y": round(max(0.0, min(1.0, float(anchor_y))), 4)}
    tx.commit()
    return {"path": str(ctx.game.path_for(h)),
            "native_source": bool(native),
            "width": target[0], "height": target[1],
            "kind": _kind(target)}


def remove(ctx, card: int):
    """撤掉这张卡的普通/灵摆卡图，回到本工具动手前的样子。"""
    card = int(card)
    recs = _records(ctx, card)
    if not recs:
        raise MDStudioError(tr("card %s has no normal card art from this tool") % card)
    undo_ids(ctx, {r.id for r in recs})
    return {"restored": True}
