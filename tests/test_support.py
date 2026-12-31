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
