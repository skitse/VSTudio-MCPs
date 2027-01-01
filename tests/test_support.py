"""Keep the dated source ledger reproducible and distinguish profile availability from evidence."""

import csv
import json
import re
from collections import Counter
from pathlib import Path

import pytest

from vstudio import registry, support
from vstudio.config import audio_path, run_dir

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def table(stem):
    with (DOCS / "research" / f"{stem}.tsv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def test_each_record_belongs_to_real_query_and_each_lead_to_its_sources():
    queries = table("queries")
    records = table("inventory")
    leads = table("leads")
    by_id = {r["id"]: r for r in records}
    assert len(by_id) == len(records)
    refs = Counter(q for r in records for q in r["queries"].split())
    for q in queries:
        assert q["status"] in {"ok", "found", "empty", "robots-blocked"}
        assert refs[q["id"]] <= int(q["hits"])
        if q["status"] in {"empty", "robots-blocked"}:
            assert refs[q["id"]] == int(q["hits"]) == 0
    assert set(refs) <= {q["id"] for q in queries}
    assert len(set(q["id"] for q in queries)) == len(queries)
    direct = {r["id"] for r in records if r["category"] == "direct"}
    assert Counter(s for c in leads for s in c["sources"].split()) == Counter(direct)
    assert len({c["id"].casefold() for c in leads}) == len(leads)
    for c in leads:
        assert c["reference"].startswith("https://") and c["screening_note"].strip()
        for key in c["sources"].split():
            assert by_id[key]["key"].casefold() == c["id"].casefold()
            assert by_id[key]["mapped_profiles"] == c["profiles"]
    for row in [*records, *leads, *queries]:
        assert not any(v.lstrip().startswith(("=", "+", "-", "@")) for v in row.values())


def test_two_unrelated_trackwright_products_are_kept_separate():
    items = {r["id"]: r for r in table("leads")}
    assert items["impalah/trackwright"]["profiles"] == "cubase-tw"
    assert items["xyz.tavlas/trackwright-fl-studio"]["profiles"] == "fl-tw"
    assert "web:w0503" in items["impalah/trackwright"]["sources"].split()


def test_alias_evidence_covers_every_published_profile():
    refs = table("tool-sources")
    catalog = registry.registry()
    actual = Counter((r["profile"], r["capability"], r["tool"]) for r in refs)
    expected = Counter(
        (k, alias, tool)
        for k, p in catalog.items()
        for alias, tool in (p["bindings"] or {"": ""}).items()
    )
    assert actual == expected
    for row in refs:
        profile = catalog[row["profile"]]
        if row["file_blob_sha"]:
            assert re.fullmatch("[0-9a-f]{40}", row["file_blob_sha"])
            assert row["reference"].lower().startswith(profile["url"].lower() + "/blob/")
            if row["tool"]:
                assert re.search(r"#L[0-9]+$", row["reference"])
        else:
            assert row["reference"].startswith("https://")


def test_public_results_do_not_depend_on_active_installations(monkeypatch, tmp_path):
    config = tmp_path / "config"
    config.write_text('[modules.betterfl]\ncommand="private"\nallow=[]')
    monkeypatch.setenv("VSTUDIO_CONFIG", str(config))
    report = support.report("serum")
    assert {r["id"] for r in report["plugins"]} >= {"serum-2"}
    levels = {r["id"]: r["level"] for r in report["profiles"]}
    assert levels["serum"] == "read" and levels["fl-serum"] == "mapped"
    assert "private" not in json.dumps(report)
    assert registry.routes("fl_serum_params")[0][2]
    assert json.loads((DOCS / "support.json").read_text()) == json.loads(
        json.dumps(support.report())
    )


def test_two_letter_takes_can_feed_another_round(tmp_path, monkeypatch):
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path))
    run = "abcd1234567890ab"
    path = run_dir(run)
    path.mkdir()
    (path / "AA.wav").touch()
    assert audio_path(run + ":AA") == path / "AA.wav"
    with pytest.raises((ValueError, FileNotFoundError)):
        audio_path(run + ":AAA")


def test_playable_study_index_and_guide_snippets():
    from vstudio import styles
    from vstudio.song import Song

    summaries = styles.describe(limit=None)
    assert summaries["total"] == len(summaries["items"])
    assert len(styles.describe()["items"]) == 12
    assert any(t[0] == "uk-garage" for t in styles.describe(query="UKG")["items"])
    for row in json.loads((DOCS / "styles.json").read_text()):
        assert (DOCS / row["audio"]).stat().st_size > 1000
        source = (DOCS / row["skill"]).read_text()
        examples = re.findall(r"```json\n(.*?)\n```", source, re.DOTALL)
        assert len(examples) >= 2
        for snippet in examples:
            layers = json.loads(snippet)["layers"]
            assert all(layer["style"] == row["id"] for layer in layers)
            data, _ = styles.compose({}, layers, {"Hook": 4})
            Song.model_validate(data)


def test_measured_provider_evidence_and_parameter_routing():
    evidence = json.loads((DOCS / "research" / "provider-probes.json").read_text())
    profiles = {p["id"]: p for p in support.profiles()}
    for item in evidence["providers"]:
        key = item["provider"]
        assert re.fullmatch("[a-f0-9]{40}", item["revision"])
        assert profiles[key]["url"] == "https://github.com/" + item["repository"]
        expected = {
            name
            for p in profiles.values()
            if p["provider"] == key
            for name in p["aliases"].values()
        }
        assert set(item["mapped_present"]) <= expected
        assert len(set(item["mapped_present"])) <= item["tools_reported"]
        if profiles[key]["level"] == "audio":
            assert any(c["wav_count"] and not c["returned_error"] for c in item["calls"])
        if profiles[key]["level"] == "read":
            assert any(not c["returned_error"] for c in item["calls"])
    for result in evidence["pazo_controls"]:
        p = profiles[result["profile"]]
        assert result["parameter_count"] > 0 and p["provider"] == "pazo"
        if p["id"].startswith("arturia-"):
            assert p["fixed"]["params"]["instrument"] == result["instrument"]


def test_repair_probe_repeats_and_contains_deliberate_faults():
    import numpy as np

    from vstudio import audio
    from vstudio.config import RATE

    signal = audio.source("repair", RATE * 4, 120)
    assert (
        signal.dtype == np.float32 and signal.shape == (2, RATE * 4) and np.isfinite(signal).all()
    )
    np.testing.assert_array_equal(signal[:, : RATE * 2], signal[:, RATE * 2 :])
    assert np.count_nonzero(abs(signal[0, RATE : RATE * 3 // 2]) == np.float32(0.36)) > 1000
    assert np.max(np.abs(signal)) < 1.0


def test_multiple_profiles_share_one_permissionless_template():
    import tomllib

    text = registry.template(
        "arturia-mini-v4", "arturia-dx7-v", "pazo-surge", "fl-serum", "fl-fabfilter"
    )
    tables = tomllib.loads(text)["modules"]
    assert set(tables) == {"pazo", "betterfl"}
    assert all(not v["allow"] for v in tables.values())
    assert text.count("list_arturia_parameters") == 1
    for op in ["list_surge_parameters", "fl_serum_params", "fl_fabfilter_params"]:
        assert op in text
