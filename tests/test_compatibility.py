import asyncio
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pytest

from vstudio import compatibility as pc
from vstudio.profiles import CARDS, read_card
from vstudio.server import discover


@pytest.mark.parametrize(("lang", "suffix"), [("en", ""), ("zh", ".zh-CN")])
def test_published_guides_match_cards(lang, suffix):
    guide = Path(f"docs/compatibility{suffix}.md").read_text()
    table = guide.split("<!-- checks:start -->\n")[1].split("\n<!-- checks:end -->")[0]
    assert table == pc.table(lang == "zh")
    assert "Kickstart 2" in table
    for row in pc.index():
        if row["result"] == "distinct":
            assert row["min_difference_db"] > max(row["max_repeat_db"], -70)
            assert row["takes"] == len(
                list(read_card(CARDS / f"{row['id']}.json").session().expand())
            )


def test_index_offline():
    with patch("vstudio.host.plugins", side_effect=AssertionError):
        checks = json.loads(asyncio.run(discover(query="OTT", tested=True)))["checks"]
        assert {x["format"] for x in checks} == {"VST3", "AU"}
        assert pc.index("kickstart")[0]["result"] == "silent"
        assert not pc.index("vital")
        assert not pc.index("@delay")


def test_no_false_positive_from_gain_alone_or_repeat_noise():
    card = read_card(CARDS / "magical-8bit.json")
    x = np.random.default_rng(8).normal(0, 0.05, (2, 44100)).astype(np.float32)

    def takes(items):
        return [(None, item, []) for item in items], {}, {}

    dry = takes([x, x * 2, x * 3])
    with patch.object(pc, "process", return_value=dry):
        assert pc.measure(card, None)["result"] == "inconclusive"
    changed = takes([x, -x, x[:, ::-1].copy()])
    with patch.object(pc, "process", side_effect=[changed, dry]):
        assert pc.measure(card, None)["result"] == "inconclusive"
    with patch.object(pc, "process", return_value=changed):
        assert pc.measure(card, None)["result"] == "distinct"


def test_changed_recipe_cannot_inherit_check(tmp_path, monkeypatch):
    reports = json.loads(pc.REPORTS.read_text())
    reports[0]["recipe"] = "old"
    p = tmp_path / "stale.json"
    p.write_text(json.dumps(reports))
    monkeypatch.setattr(pc, "REPORTS", p)
    with pytest.raises(ValueError, match="recheck"):
        pc.index()
