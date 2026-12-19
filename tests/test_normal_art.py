"""普通 512×512 / 灵摆 512×1024 卡图的回归测试。"""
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


def test_fit_cover_square_keeps_alpha():
    img = Image.new("RGBA", (512, 512), (255, 0, 0, 128))
    out = NA.fit_cover(img)
    assert out.size == (512, 512)
    assert out.getpixel((0, 0))[3] == 128


def test_fit_cover_wide_and_tall_center_crop():
    wide = Image.new("RGBA", (1024, 512), (255, 0, 0, 255))
    tall = Image.new("RGBA", (512, 1024), (0, 0, 255, 255))
    assert NA.fit_cover(wide).size == (512, 512)
    assert NA.fit_cover(tall).size == (512, 512)


def test_target_size_distinguishes_pendulum():
    assert NA.target_size(_ctx(), 1, code=13) == (512, 1024)
    assert NA.target_size(_ctx(), 1, code=0) == (512, 512)


def test_fit_cover_pendulum_target():
    img = Image.new("RGBA", (1024, 1024), (10, 20, 30, 255))
    out = NA.fit_cover(img, (512, 1024))
    assert out.size == (512, 1024)


def test_fit_cover_anchor_selects_left_or_right():
    img = Image.new("RGBA", (1024, 512), (255, 0, 0, 255))
    right = Image.new("RGBA", (512, 512), (0, 0, 255, 255))
    img.paste(right, (512, 0))
    left_crop = NA.fit_cover(img, (512, 512), anchor_x=0.0, anchor_y=0.5)
    right_crop = NA.fit_cover(img, (512, 512), anchor_x=1.0, anchor_y=0.5)
    assert left_crop.getpixel((0, 0))[:3] == (255, 0, 0)
    assert right_crop.getpixel((0, 0))[:3] == (0, 0, 255)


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
    assert st["reason"]


def test_status_accepts_pendulum_512x1024(monkeypatch, tmp_path):
    from mdstudio.ops import overframe as OF

    img = Image.new("RGBA", (512, 1024), (0, 0, 255, 255))
    meta = {"width": 512, "height": 1024, "native": False, "overframe": False}
    monkeypatch.setattr(OF, "read_illust", lambda ctx, card: (img, meta))
    monkeypatch.setattr(OF, "gate_registered", lambda ctx: set())
    monkeypatch.setattr(NA, "_scratch_path", lambda ctx, card: tmp_path / "x.png")

    st = NA.status(_ctx(), 1, code=13)
    assert st["eligible"] is True
    assert st["target_width"] == 512
    assert st["target_height"] == 1024
    assert st["kind"] == "pendulum"


def test_apply_refuses_when_already_modified(monkeypatch, tmp_path):
    src = tmp_path / "new.png"
    Image.new("RGBA", (64, 64), (1, 2, 3, 255)).save(src)
    rec = SimpleNamespace(card=1, op="normalart.set")
    with pytest.raises(Exception, match="normal card art|普通卡图"):
        NA.apply(_ctx([rec]), 1, src)
