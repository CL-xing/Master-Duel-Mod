"""普通 / 灵摆卡图的回归测试。"""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "core"))

from mdstudio.core.baseline import family_for  # noqa: E402
from mdstudio.ops import normal_art as NA  # noqa: E402
from mdstudio.ops import tx as TX  # noqa: E402


class _Journal:
    def __init__(self, records=()):
        self.records = list(records)

    def for_card(self, card, ops=None):
        return [r for r in self.records
                if r.card == card and (ops is None or r.op in ops)]

    def load(self):
        return list(self.records)


def _ctx(records=()):
    return SimpleNamespace(journal=_Journal(records), game=None)


def test_shape_contract_accepts_square_and_tall_only():
    assert NA.shape_kind(512, 512) == "normal"
    assert NA.shape_kind(1024, 1024) == "normal"
    assert NA.shape_kind(512, 1024) == "pendulum"
    assert NA.shape_kind(1024, 2048) == "pendulum"
    assert NA.shape_kind(704, 1024) == "other"


def test_frame_art_windows_match_actual_frames():
    # 卡片坐标下的 704×1024 插图区；与参考工具显示的一致。
    assert NA.frame_art_window(2) == (88.0, 190.0, 529.0, 529.0)
    assert NA.frame_art_window(14) == (50.0, 185.0, 605.0, 452.0)


def test_all_compatible_frames_share_art_window():
    # frame_options 只测每种形状的一组共同插图区；这里验证当前内置卡框确实一致。
    for kind, expected in (("normal", (88.0, 190.0, 529.0, 529.0)),
                           ("pendulum", (50.0, 185.0, 605.0, 452.0))):
        ids = NA._compatible_ids(kind)
        assert ids
        for fid in ids:
            assert NA.frame_art_window(fid) == expected


def test_frame_options_only_offer_matching_shape():
    normal_ids = {f["id"] for f in NA.frame_options("normal")}
    pendulum_ids = {f["id"] for f in NA.frame_options("pendulum")}
    assert 2 in normal_ids and 14 not in normal_ids
    assert 14 in pendulum_ids and 2 not in pendulum_ids


def test_pendulum_storage_window_matches_card_frame():
    art_window = NA.frame_art_window(14)
    x, y, w, h = NA.storage_window(512, 1024, art_window)
    assert 0 <= x < 2
    assert 0 <= y < 2
    assert 510 <= w <= 512
    assert 596 <= h <= 598


def test_pendulum_preview_reads_art_window():
    art_window = NA.frame_art_window(14)
    x, y, w, h = NA._window_box(512, 1024, art_window)
    storage = Image.new("RGBA", (512, 1024), (0, 0, 0, 0))
    storage.paste(Image.new("RGBA", (w, h), (0, 200, 0, 255)), (x, y))
    preview = NA._preview_from_storage(storage, "pendulum", art_window)
    assert preview.size == (605, 452)
    assert preview.getpixel((300, 220))[:3] == (0, 200, 0)


def test_show_whole_image_leaves_transparent_bars():
    art_window = NA.frame_art_window(2)
    source = Image.new("RGBA", (100, 200), (255, 0, 0, 255))
    # “显示整图”：按较短的边算，100×200 只占画框中间一部分
    scale = min(art_window[2] / source.width, art_window[3] / source.height)
    storage, _, _ = NA.compose_storage(source, "normal", (512, 512), art_window, scale)
    preview = NA._preview_from_storage(storage, "normal", art_window)
    assert preview.size == (529, 529)
    assert preview.getpixel((264, 264))[:3] == (255, 0, 0)
    assert preview.getpixel((0, 264))[3] == 0


def test_fill_image_scales_and_offsets():
    art_window = NA.frame_art_window(2)
    source = Image.new("RGBA", (100, 100), (255, 0, 0, 255))
    fit = max(art_window[2] / source.width, art_window[3] / source.height)
    storage, ox, oy = NA.compose_storage(source, "normal", (512, 512), art_window, fit)
    preview = NA._preview_from_storage(storage, "normal", art_window)
    assert preview.getpixel((264, 264))[:3] == (255, 0, 0)
    assert (ox, oy) == (0.0, 0.0)


def test_render_storage_can_render_pendulum_with_offsets():
    art_window = NA.frame_art_window(14)
    source = Image.new("RGBA", (100, 100), (0, 200, 0, 255))
    fit = max(art_window[2] / source.width, art_window[3] / source.height)
    storage, _, _ = NA.compose_storage(
        source, "pendulum", (512, 1024), art_window, fit, offset_x=100, offset_y=0)
    preview = NA._preview_from_storage(storage, "pendulum", art_window)
    assert preview.size == (605, 452)
    assert preview.getpixel((300, 220))[:3] == (0, 200, 0)


def test_show_whole_image_on_pendulum_keeps_side_bars():
    art_window = NA.frame_art_window(14)
    source = Image.new("RGBA", (100, 200), (255, 0, 255, 255))
    scale = min(art_window[2] / source.width, art_window[3] / source.height)
    storage, _, _ = NA.compose_storage(source, "pendulum", (512, 1024), art_window, scale)
    preview = NA._preview_from_storage(storage, "pendulum", art_window)
    assert preview.size == (605, 452)
    assert preview.getpixel((302, 226))[:3] == (255, 0, 255)
    assert preview.getpixel((0, 226))[3] == 0
    assert preview.getpixel((604, 226))[3] == 0


def test_pendulum_composition_offsets_visibly():
    art_window = NA.frame_art_window(14)
    source = Image.new("RGBA", (100, 100), (255, 0, 0, 255))
    source.paste(Image.new("RGBA", (50, 100), (0, 0, 255, 255)), (50, 0))
    fit = max(art_window[2] / source.width, art_window[3] / source.height)
    storage, _, _ = NA.compose_storage(
        source, "pendulum", (512, 1024), art_window, fit, offset_x=100, offset_y=0)
    preview = NA._preview_from_storage(storage, "pendulum", art_window)
    # 100px 的偏移会让红蓝分界从 302 移到约 402。
    assert preview.getpixel((360, 226))[:3] == (255, 0, 0)
    assert preview.getpixel((440, 226))[:3] == (0, 0, 255)


def test_family_maps_to_art_for_restore():
    assert family_for("normalart.set") == "normalart"
    assert "normalart" in TX.RESTORE_FAMILIES
    assert TX._KIND_OF_FAMILY["normalart"] == "art"
    assert "normalart" in TX._FAMILIES_OF_KIND["art"]


def test_undo_summary_uses_art_kind():
    rec = SimpleNamespace(card=1234, op="normalart.set", modified={"a/b": "x"},
                          created=[], meta={"source": "new.png"}, time=1.0)
    out = TX.undo_summaries([rec])
    assert (1234, "art") in out
    assert out[(1234, "art")]["files"] == 1


def test_status_overframe_is_not_eligible(monkeypatch, tmp_path):
    from mdstudio.ops import overframe as OF

    img = Image.new("RGBA", (704, 1024))
    meta = {"width": 704, "height": 1024, "native": False, "overframe": True}
    monkeypatch.setattr(OF, "read_illust", lambda ctx, card: (img, meta))
    monkeypatch.setattr(OF, "gate_registered", lambda ctx: {1})
    monkeypatch.setattr(NA, "_scratch_path", lambda ctx, card: tmp_path / "x.png")

    st = NA.status(_ctx(), 1, frame=2, code=0)
    assert st["exists"] is True
    assert st["registered"] is True
    assert st["eligible"] is False
    assert st["kind"] == "other"
    assert st["frames"] == []
    assert st["reason"]


def test_status_pendulum_uses_frame_art_window(monkeypatch, tmp_path):
    from mdstudio.ops import overframe as OF

    img = Image.new("RGBA", (512, 1024), (0, 0, 255, 255))
    meta = {"width": 512, "height": 1024, "native": False, "overframe": False}
    monkeypatch.setattr(OF, "read_illust", lambda ctx, card: (img, meta))
    monkeypatch.setattr(OF, "gate_registered", lambda ctx: set())
    monkeypatch.setattr(NA, "_scratch_path", lambda ctx, card: tmp_path / "x.png")

    st = NA.status(_ctx(), 1, frame=14, code=0)
    assert st["eligible"] is True
    assert st["kind"] == "pendulum"
    assert st["frame"] == 14
    assert st["storage_width"] == 512
    assert st["storage_height"] == 1024
    assert st["display_width"] == 605
    assert st["display_height"] == 452
    assert st["frame_path"].endswith("card_frame14.png")


def test_status_normal_uses_actual_art_window(monkeypatch, tmp_path):
    from mdstudio.ops import overframe as OF

    img = Image.new("RGBA", (1024, 1024), (255, 0, 0, 255))
    meta = {"width": 1024, "height": 1024, "native": False, "overframe": False}
    monkeypatch.setattr(OF, "read_illust", lambda ctx, card: (img, meta))
    monkeypatch.setattr(OF, "gate_registered", lambda ctx: set())
    monkeypatch.setattr(NA, "_scratch_path", lambda ctx, card: tmp_path / "x.png")

    st = NA.status(_ctx(), 1, frame=2, code=0)
    assert st["eligible"] is True
    assert st["kind"] == "normal"
    assert st["display_width"] == 529
    assert st["display_height"] == 529
    assert any(f["id"] == 2 for f in st["frames"])


def test_apply_refuses_when_already_modified(monkeypatch, tmp_path):
    src = tmp_path / "new.png"
    Image.new("RGBA", (64, 64), (1, 2, 3, 255)).save(src)
    rec = SimpleNamespace(card=1, op="normalart.set")
    with pytest.raises(Exception, match="normal card art|普通卡图"):
        NA.apply(_ctx([rec]), 1, src)


class _FakeTx:
    def __init__(self, ctx, op, card):
        self.rec = SimpleNamespace(meta=None)
        self.files = []

    def put_file(self, h, payload):
        self.files.append((h, payload))

    def commit(self):
        pass


def _apply_ctx(tmp_path):
    game = SimpleNamespace(path_for=lambda h: tmp_path / "out.bin")
    return SimpleNamespace(journal=_Journal(), game=game)


def _mock_apply(monkeypatch, tmp_path, current):
    """替换掉 bundle 读写，只保留卡图构图与存储映射代码。"""
    from mdstudio.ops import overframe as OF

    src = tmp_path / "source.bundle"
    src.write_bytes(b"ORIGINAL")
    captured = {}

    def fake_replace(original, storage):
        captured["storage"] = storage.copy()
        return b"REPLACED"

    monkeypatch.setattr(OF, "gate_registered", lambda ctx: set())
    monkeypatch.setattr(OF, "ours", lambda ctx: set())
    monkeypatch.setattr(OF, "find_illust", lambda ctx, card: (src, False))
    monkeypatch.setattr(OF, "read_illust", lambda ctx, card: (
        current, {"width": current.width, "height": current.height,
                  "native": False, "overframe": False}))
    monkeypatch.setattr(OF, "illust_logical", lambda card: f"Card/Images/Illust/tcg/{card}")
    monkeypatch.setattr(OF, "_replace_illust", fake_replace)
    monkeypatch.setattr(NA, "Tx", _FakeTx)
    return captured


def test_apply_normal_writes_full_card_mapping(monkeypatch, tmp_path):
    captured = _mock_apply(monkeypatch, tmp_path, Image.new("RGBA", (512, 512)))
    image = tmp_path / "new.png"
    Image.new("RGBA", (100, 200), (255, 0, 0, 255)).save(image)
    art_window = NA.frame_art_window(2)
    fit = min(art_window[2] / 100, art_window[3] / 200)
    result = NA.apply(_apply_ctx(tmp_path), 7, image, frame=2, image_scale=fit, code=0)
    assert result["kind"] == "normal"
    assert result["frame"] == 2
    storage = captured["storage"]
    assert storage.size == (512, 512)
    preview = NA._preview_from_storage(storage, "normal", art_window)
    assert preview.size == (529, 529)
    assert preview.getpixel((264, 264))[:3] == (255, 0, 0)
    assert preview.getpixel((0, 264))[3] == 0


def test_apply_pendulum_writes_full_texture_mapping(monkeypatch, tmp_path):
    captured = _mock_apply(monkeypatch, tmp_path, Image.new("RGBA", (512, 1024)))
    image = tmp_path / "new.png"
    Image.new("RGBA", (100, 200), (0, 200, 0, 255)).save(image)
    art_window = NA.frame_art_window(14)
    fit = max(art_window[2] / 100, art_window[3] / 200)
    result = NA.apply(_apply_ctx(tmp_path), 8, image, frame=14, image_scale=fit, code=0)
    assert result["kind"] == "pendulum"
    storage = captured["storage"]
    assert storage.size == (512, 1024)
    preview = NA._preview_from_storage(storage, "pendulum", art_window)
    assert preview.size == (605, 452)
    assert preview.getpixel((302, 226))[:3] == (0, 200, 0)
