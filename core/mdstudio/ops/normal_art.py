"""普通 512×512 卡图：原地替换游戏的标准卡图，不改超框登记。

游戏里普通卡的插图资源与超框卡图是同一个 bundle：``Card/Images/Illust/tcg/<卡号>``。
超框卡把它换成 704×1024（或 512×1024 满画幅）并往 ``of_card_asset`` 写登记；
普通卡图只把这张 512×512 的插图换成玩家给的图，登记表一行都不动。

这里刻意把范围收窄：
* 只处理当前确实是 512×512 的普通卡图；
* 已经登记成超框（官方或本工具做的）的卡不走这条路，避免 512 图配超框登记；
* 同一张卡已有本工具的普通卡图时先点「复原」才能再生成，跟超框、动画同一口径。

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


def _records(ctx, card: int):
    return ctx.journal.for_card(int(card), OPS)


def has_ours(ctx, card: int) -> bool:
    return bool(_records(ctx, card))


def ours(ctx) -> set:
    return {int(r.card) for r in ctx.journal.load() if r.card and r.op in OPS}


def fit_cover(img: Image.Image, size: int = SIZE) -> Image.Image:
    """把任意尺寸的图按比例放大后居中裁成 size×size，保留透明通道。"""
    img = img.convert("RGBA")
    if img.size == (size, size):
        return img
    k = max(size / max(img.width, 1), size / max(img.height, 1))
    w = max(size, int(round(img.width * k)))
    h = max(size, int(round(img.height * k)))
    if (w, h) != img.size:
        img = img.resize((w, h), Image.LANCZOS)
    left = (w - size) // 2
    top = (h - size) // 2
    return img.crop((left, top, left + size, top + size))


def _scratch_path(ctx, card: int) -> Path:
    d = runtime.data_dir() / "normalart"
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{int(card)}_game.png"


def status(ctx, card: int) -> dict:
    """这张卡的普通卡图状况。返回的 path 是导出到缓存的当前卡图，供界面预览。"""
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
    normal = (w, h) == (SIZE, SIZE) and not meta.get("overframe")
    eligible = normal and not registered and not ours_here
    if ours_here:
        reason = tr("this card already has normal card art from this tool; restore it first")
    elif registered:
        reason = tr("this card is registered as over-frame card art; use the over-frame page")
    elif not normal:
        reason = tr("this card is not a standard 512x512 illustration (%sx%s)") % (w, h)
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
        "normal": normal,
        "overframe": bool(meta.get("overframe")),
        "registered": registered,
        "ours": ours_here,
        "eligible": eligible,
        "reason": reason,
    }


def apply(ctx, card: int, image, dry_run: bool = False):
    """把 image 处理成 512×512 并写进当前账号的卡图 bundle。"""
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
    if cur.size != (SIZE, SIZE) or meta.get("overframe"):
        raise MDStudioError(tr("card %s is not a standard 512x512 illustration (%sx%s)")
                           % (card, cur.width, cur.height))

    with Image.open(image) as im:
        img = fit_cover(im)

    tx = Tx(ctx, OP, card)
    h = get_crc(OF.illust_logical(card))
    tx.put_file(h, OF._replace_illust(src.read_bytes(), img))
    tx.rec.meta = {"source": str(image), "size": SIZE, "native_source": bool(native)}
    tx.commit()
    return {"path": str(ctx.game.path_for(h)),
            "native_source": bool(native),
            "width": SIZE, "height": SIZE}


def remove(ctx, card: int):
    """撤掉这张卡的普通卡图，回到本工具动手前的样子。"""
    card = int(card)
    recs = _records(ctx, card)
    if not recs:
        raise MDStudioError(tr("card %s has no normal card art from this tool") % card)
    undo_ids(ctx, {r.id for r in recs})
    return {"restored": True}
