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


def test_pendulum_display_uses_visible_art_window():
    assert NA.display_size("pendulum", 512, 1024) == (512, 383)
    assert NA.display_size("pendulum", 1024, 2048) == (1024, 765)
    assert NA.display_size("normal", 512, 512) == (512, 512)


def test_pendulum_storage_window_matches_card_frame():
    x, y, w, h = NA.storage_window(512, 1024)
    assert 0 <= x < 2
    assert 0 <= y < 2
    assert 510 <= w <= 512
    assert 596 <= h <= 598


def test_render_display_scales_and_offsets():
    source = Image.new("RGBA", (100, 100), (255, 0, 0, 255))
    canvas = NA.render_display(source, 512, 512, 1.0)
    assert canvas.size == (512, 512)
    assert canvas.getpixel((256, 256))[:3] == (255, 0, 0)
    assert canvas.getpixel((0, 0))[3] == 0

    moved = NA.render_display(source, 512, 512, 1.0, offset_x=100, offset_y=0)
    assert moved.getpixel((356, 256))[:3] == (255, 0, 0)
    assert moved.getpixel((156, 256))[3] == 0


def test_pendulum_roundtrip_uses_art_window_not_full_texture():
    display = Image.new("RGBA", (512, 383), (0, 200, 0, 255))
    storage = NA._encode_storage(display, "pendulum", 512, 1024)
    assert storage.size == (512, 1024)
    assert storage.getpixel((256, 100))[:3] == (0, 200, 0)
    assert storage.getpixel((256, 900))[3] == 0

    preview = NA._preview_from_storage(storage, "pendulum")
    assert preview.size == (512, 383)
    assert preview.getpixel((256, 191))[:3] == (0, 200, 0)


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

    st = NA.status(_ctx(), 1)
    assert st["exists"] is True
    assert st["registered"] is True
    assert st["eligible"] is False
    assert st["kind"] == "other"
    assert st["reason"]


def test_status_pendulum_uses_display_window(monkeypatch, tmp_path):
    from mdstudio.ops import overframe as OF

    img = Image.new("RGBA", (512, 1024), (0, 0, 255, 255))
    meta = {"width": 512, "height": 1024, "native": False, "overframe": False}
    monkeypatch.setattr(OF, "read_illust", lambda ctx, card: (img, meta))
    monkeypatch.setattr(OF, "gate_registered", lambda ctx: set())
    monkeypatch.setattr(NA, "_scratch_path", lambda ctx, card: tmp_path / "x.png")

    st = NA.status(_ctx(), 1)
    assert st["eligible"] is True
    assert st["kind"] == "pendulum"
    assert st["storage_width"] == 512
    assert st["storage_height"] == 1024
    assert st["display_width"] == 512
    assert st["display_height"] == 383


def test_status_accepts_higher_resolution_square(monkeypatch, tmp_path):
    from mdstudio.ops import overframe as OF

    img = Image.new("RGBA", (1024, 1024), (255, 0, 0, 255))
    meta = {"width": 1024, "height": 1024, "native": False, "overframe": False}
    monkeypatch.setattr(OF, "read_illust", lambda ctx, card: (img, meta))
    monkeypatch.setattr(OF, "gate_registered", lambda ctx: set())
    monkeypatch.setattr(NA, "_scratch_path", lambda ctx, card: tmp_path / "x.png")

    st = NA.status(_ctx(), 1)
    assert st["eligible"] is True
    assert st["kind"] == "normal"
    assert st["display_width"] == 1024
    assert st["display_height"] == 1024


def test_apply_refuses_when_already_modified(monkeypatch, tmp_path):
    src = tmp_path / "new.png"
    Image.new("RGBA", (64, 64), (1, 2, 3, 255)).save(src)
    rec = SimpleNamespace(card=1, op="normalart.set")
    with pytest.raises(Exception, match="normal card art|普通卡图"):
        NA.apply(_ctx([rec]), 1, src)
