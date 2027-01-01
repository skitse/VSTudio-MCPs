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


def test_trusted_standalone_bundles(tmp_path, monkeypatch):
    import sys
    from types import SimpleNamespace

    from vstudio import host

    config = tmp_path / "config.toml"
    monkeypatch.setenv("VSTUDIO_CONFIG", str(config))
    bundle = tmp_path / "Test Synth.vst3"
    bundle.mkdir()
    installed = []
    monkeypatch.setitem(
        sys.modules,
        "pedalboard",
        SimpleNamespace(VST3Plugin=SimpleNamespace(installed_plugins=installed)),
    )
    config.write_text(f'vst3_paths = ["{bundle}", "{bundle}", "{tmp_path}/missing.vst3"]')
    assert host.plugins() == [str(bundle.resolve())]
    assert host.resolve("test synth") == str(bundle.resolve())
    with pytest.raises(ValueError, match="got 0"):
        host.resolve(str(bundle))
    installed.append(str(tmp_path / "elsewhere" / bundle.name))
    with pytest.raises(ValueError, match="got 2"):
        host.resolve(bundle.name)


@pytest.mark.parametrize("paths", ["path", [1], ["relative.vst3"], ["/tmp/example.component"]])
def test_invalid_standalone_paths(paths):
    from vstudio import host

    with (
        patch.object(host, "settings", return_value={"vst3_paths": paths}),
        pytest.raises(ValueError),
    ):
        host.plugins()


def test_open_synth_plan_uses_verified_settings():
    from vstudio.plan import Session

    rows = pc.index("open-source")
    assert rows and all(r["release_url"].startswith("https://github.com/") for r in rows)
    recipes = {r["plugin"]: r["recipe_values"] for r in rows if r["result"] == "distinct"}
    plan = Session.model_validate_json(Path("examples/open-synths.json").read_text())
    assert len(list(plan.expand())) == plan.limit == 6
    for take in plan.takes:
        for stage in take.chain:
            for key, values in stage.sweep.items():
                assert set(values) <= set(recipes[stage.plugin][key])
