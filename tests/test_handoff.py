"""Music data flow across specialist MCPs without loading additional top-level tools."""

import asyncio
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
import soundfile as sf

from vstudio import mixes, modules
from vstudio.config import RATE


@pytest.fixture(autouse=True)
def local(tmp_path, monkeypatch):
    cfg = tmp_path / "config.toml"
    cfg.write_text(
        "provider_slots=1\n"
        + "".join(
            f'[modules.{name}]\nallow=["{name}"]\n'
            for name in ["write", "render", "measure", "missing"]
        )
    )
    monkeypatch.setenv("VSTUDIO_CONFIG", str(cfg))
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path / "music"))


def job(name, **args):
    return dict(module=name, calls=[dict(tool=name, args=args)])


def run(jobs, **kwargs):
    return asyncio.run(mixes.run(mixes.Batch(jobs=jobs, **kwargs)))


async def fake(name, cfg, calls, describe, *, chars, **kwargs):
    return await modules.perform(None, cfg, calls, chars, **kwargs)


def test_forward_midi_to_render_then_analyze_and_mix(monkeypatch):
    trace = []

    async def action(cfg, op, args, out):
        trace.append(op)
        if op == "write":
            (out / "notes.mid").write_bytes(b"data")
            return {"location": "/unrelated.mid"}
        if op == "render":
            path = Path(args["nested"][0]["midi"])
            assert path.read_bytes() == b"data"
            path.write_bytes(b"consumer edits a copy")
            sf.write(args["to"], np.sin(np.arange(RATE) * 0.2) * 0.1, RATE)
        if op == "measure":
            return {"frames": sf.info(args["path"]).frames}
        return {}

    monkeypatch.setattr(modules, "other", action)
    monkeypatch.setattr(modules, "execute", fake)
    jobs = {
        "notes": job("write", dir="$out"),
        "synth": job("render", nested=[dict(midi="$from:notes:1")], to="$wav"),
        "ears": job("measure", path="$from:synth:1:1") | dict(report=True),
    }
    out, preview = run(jobs, tracks={"Part": dict(source="$synth")}, seconds=1)
    assert trace == ["write", "render", "measure"]
    assert (
        list(out["reports"]) == ["ears"] and out["reports"]["ears"][0]["result"]["frames"] == RATE
    )
    assert preview.startswith(b"RIFF") and out["stats"]["tracks"] == 1
    assert next((modules.workspace() / "imports").glob("*/notes.mid")).read_bytes() == b"data"


def test_previous_call_requires_explicit_index_when_ambiguous(monkeypatch):
    async def action(cfg, op, args, out):
        if op == "write":
            for n in ["b", "a"]:
                (out / f"{n}.mid").write_bytes(n.encode())
        else:
            assert Path(args["midi"]).read_bytes() == b"b"
        return {}

    monkeypatch.setattr(modules, "other", action)

    def call(token):
        return asyncio.run(
            modules.perform(
                None, {}, [{"tool": "write"}, {"tool": "render", "args": {"midi": token}}], 300
            )
        )

    with pytest.raises(ValueError, match="2 files"):
        call("$file:1")
    rows = call("$file:1:2")
    assert len(rows[0]["files"]) == 2 and not rows[1].get("files")


@pytest.mark.parametrize(
    "token",
    [
        "$file:1",
        "$file:0",
        "$from:y:1",
        "$from:x:2",
        "$from:x:1:0",
        "$from:unknown:1",
        "$from:x:1:9:2",
    ],
)
def test_invalid_link_prevents_all_calls(monkeypatch, token):
    async def surprise(*a, **kw):
        pytest.fail("ran a job before checking its dependencies")

    monkeypatch.setattr(modules, "execute", surprise)
    with pytest.raises(ValueError):
        run({"x": job("write"), "y": job("render", midi=token), "future": job("measure")})


def test_link_cannot_take_paths_from_text_or_symlinks(tmp_path, monkeypatch):
    secret = tmp_path / "user.mid"
    secret.write_bytes(b"outside")
    seen = []

    async def action(cfg, op, args, out):
        seen.append(op)
        if op == "write":
            (out / "link.mid").symlink_to(secret)
            (out / "link.wav").symlink_to(secret)
            (out / "hidden.txt").write_text("ignore")
        return {"file": str(secret)}

    monkeypatch.setattr(modules, "execute", fake)
    monkeypatch.setattr(modules, "other", action)
    result, _ = run(
        {
            "notes": job("write"),
            "synth": job("render", midi="$from:notes:1"),
            "third": job("measure", wav="$from:synth:1"),
            "unrelated": job("missing"),
        }
    )
    assert result["failed"] and seen == ["write", "missing"]
    assert "error" in result["jobs"]["third"]
    assert not result["jobs"]["notes"][0]["sources"]


def test_structured_failure_cannot_be_used_as_an_output():
    class Peer:
        async def call_tool(self, op, args):
            assert op == "failed"
            return SimpleNamespace(
                isError=False, content=[], structuredContent={"ok": False, "error": "no clip"}
            )

    rows = asyncio.run(modules.perform(Peer(), {}, [dict(tool="failed"), dict(tool="other")], 800))
    assert (
        len(rows) == 1
        and rows[0]["error"]
        and json.loads(json.dumps(rows[0]["result"]))["ok"] is False
    )


def test_alias_binds_the_right_instrument_and_does_not_bypass_permissions(tmp_path):
    cfg = tmp_path / "config.toml"
    cfg.write_text('[modules.pazo]\nallow=["list_arturia_parameters","list_catalog"]\n')
    for model, expected in [("arturia-dx7-v", "DX7 V"), ("arturia-acid-v", "Acid V")]:
        name, _, calls, _ = modules.prepare(model, [{"tool": "@params"}])
        assert name == "pazo"
        assert calls == [dict(tool="list_arturia_parameters", args={"instrument": expected})]
    with pytest.raises(ValueError, match="Conflicting selector"):
        modules.prepare("arturia-dx7-v", [dict(tool="@params", args={"instrument": "Acid V"})])
    with pytest.raises(ValueError, match="allowed"):
        modules.prepare("arturia-dx7-v", [{"tool": "@create"}])
    _, _, calls, _ = modules.prepare("pazo", [dict(tool="@presets", args={"query": "keys"})])
    assert calls == [
        dict(tool="list_catalog", args={"query": "keys", "category": "arturia_presets"})
    ]
    assert (
        modules.prepare("pazo", [{"tool": "@instruments"}])[2][0]["args"]["category"]
        == "arturia_instruments"
    )
    cfg.write_text(
        '[modules.pazo]\nallow=["alt"]\n[modules.arturia-dx7-v.bindings]\nparams="alt"\n'
    )
    assert modules.prepare("arturia-dx7-v", [{"tool": "@params"}])[2] == [dict(tool="alt")]


def test_arturia_controls_match_backend_without_mutating_schemas(tmp_path, monkeypatch):
    from contextlib import asynccontextmanager

    (tmp_path / "config.toml").write_text('[modules.pazo]\nallow=["list_arturia_parameters"]')
    schema = {
        "type": "object",
        "properties": {"instrument": {"type": "string"}},
        "required": ["instrument"],
    }

    async def catalog(refresh):
        return [SimpleNamespace(name="list_arturia_parameters", inputSchema=schema)]

    @asynccontextmanager
    async def conn(*args):
        yield SimpleNamespace(catalog=catalog)

    monkeypatch.setattr(modules, "transport", conn)
    for name, inst in [("arturia-dx7-v", "DX7 V"), ("arturia-mini-v4", "Mini V4")]:
        desc = asyncio.run(modules.batch(name, describe="@params"))
        assert desc["properties"]["instrument"]["const"] == inst and not desc["required"]
    assert (
        schema["required"] == ["instrument"] and "const" not in schema["properties"]["instrument"]
    )


@pytest.mark.parametrize(
    "payload,expected",
    [
        ({"device": {"parameters": [{"name": "Drive"}]}}, ["Drive"]),
        ({"parameters": {"osc_drive": {"range": [0, 1]}, "decay": {}}}, ["osc_drive"]),
        (
            {"parameters": [{"key": "pre_drive"}, {"alias": "Drive_A"}, {"xml_tag": "post_drive"}]},
            ["pre_drive", "Drive_A", "post_drive"],
        ),
    ],
)
def test_compact_filter_for_mixed_provider_formats(payload, expected):
    assert modules.select_parameters(payload, "DrIvE", True) == dict(
        count=len(expected), parameters=expected
    )
    assert len(modules.select_parameters(payload, "drive")["parameters"]) == len(expected)


def test_vocal_engine_json_becomes_one_playable_source():
    import base64

    from vstudio.audio import encode

    payload = base64.b64encode(encode(np.ones((1, 4800), dtype=np.float32) * 0.2, 48000)).decode()

    class Peer:
        async def call_tool(self, op, args):
            txt = json.dumps({"ok": True, "preset_id": "A", "wav_base64": payload})
            return SimpleNamespace(
                isError=False,
                content=[SimpleNamespace(type="text", text=txt)],
                structuredContent=None,
            )

    result = asyncio.run(modules.perform(Peer(), {}, [{"tool": "render_score"}], 300))[0]
    assert result["result"] == {"ok": True, "preset_id": "A"}
    assert len(result["sources"]) == 1 and sf.info(result["sources"][0]).samplerate == 48000
    assert "base64" not in json.dumps(result)


def test_invalid_audio_is_rejected_before_staging(tmp_path):
    import base64

    from vstudio.handoff import inline_wav

    path = tmp_path / "bad.wav"
    with pytest.raises(ValueError, match="Invalid WAV"):
        inline_wav(base64.b64encode(b"not audio").decode(), path)
    assert not path.exists()


def test_maschine_requires_explicit_device_configuration(monkeypatch):
    from vstudio.registry import MASCHINE_ENDPOINT

    def stop(url):
        raise RuntimeError("transport requested")

    monkeypatch.setattr(modules, "streamable_http_client", stop)

    async def probe(**cfg):
        async with modules.mcp_client(cfg):
            pytest.fail("unexpected connection")

    for url in (
        MASCHINE_ENDPOINT,
        "http://example.net/mcp",
        "http://maschine-plus.local:3019/other",
    ):
        with pytest.raises(ValueError, match="loopback"):
            asyncio.run(probe(url=url))
    with pytest.raises(ValueError, match="loopback"):
        asyncio.run(probe(url="http://example.net/mcp", device="maschine-plus"))
    with pytest.raises(RuntimeError, match="transport requested"):
        asyncio.run(probe(url=MASCHINE_ENDPOINT, device="maschine-plus"))


def test_matrix_checks_one_backend_once_and_no_tools(tmp_path, monkeypatch):
    from contextlib import asynccontextmanager

    (tmp_path / "config.toml").write_text(
        '[modules.pazo]\nallow=["list_arturia_parameters"]\n[modules.plugshell]\ntype="plugshell"\n[modules.muser]\nallow=[]'
    )
    trace = []

    @asynccontextmanager
    async def client(cfg):
        if not cfg["allow"]:
            raise OSError("offline")

        async def catalog():
            trace.append("list")
            return [
                SimpleNamespace(name=name)
                for name in ["list_arturia_parameters", "describe_arturia_preset"]
            ]

        yield SimpleNamespace(catalog=catalog)

    monkeypatch.setattr(modules, "mcp_client", client)
    result = asyncio.run(
        modules.probe_profiles(
            ["arturia-mini-v4", "arturia-dx7-v", "muser", "fl-serum", "plugshell"]
        )
    )
    assert trace == ["list"]
    assert result["arturia-dx7-v"]["ready"] == ["params"]
    assert result["arturia-mini-v4"]["disabled"] == ["inspect"]
    assert result["arturia-mini-v4"]["missing"] == ["create", "export"]
    assert result["fl-serum"] == {"provider": "betterfl", "status": "unconfigured"}
    assert result["muser"]["status"] == "unavailable"
    assert result["plugshell"]["status"] == "no_mcp_discovery"


def test_dependency_order_survives_json_sorting(monkeypatch):
    executed = []

    async def action(cfg, op, args, out):
        executed.append(op)
        if op == "write":
            (out / "take.mid").write_bytes(b"notes")
        if op == "render":
            assert Path(args["midi"]).read_bytes() == b"notes"
            sf.write(out / "print.wav", np.zeros(200), 8000)
        if op == "measure":
            assert sf.info(args["input"]).frames == 200
        return {"ok": True}

    monkeypatch.setattr(modules, "execute", fake)
    monkeypatch.setattr(modules, "other", action)
    jobs = {
        "writer": job("write"),
        "synth": job("render", midi="$from:writer:1"),
        "analysis": job("measure", input="$from:synth:1"),
    }
    result, _ = run(json.loads(json.dumps(jobs, sort_keys=True)))
    assert executed == ["write", "render", "measure"]
    assert list(result["jobs"]) == ["analysis", "synth", "writer"]


def test_cycles_never_start_a_provider(monkeypatch, tmp_path):
    async def never(*args, **kwargs):
        pytest.fail("a provider started before cycle validation")

    monkeypatch.setattr(modules, "execute", never)
    with pytest.raises(ValueError, match="Cyclic"):
        run({"x": job("write", f="$from:y:1"), "y": job("render", f="$from:x:1")})
    (tmp_path / "config.toml").write_text(
        '[modules.write]\nresource="daw"\nallow=["write"]\n[modules.render]\nresource="daw"\nallow=["render"]'
    )
    with pytest.raises(ValueError, match="Cyclic"):
        run({"x": job("write", f="$from:y:1"), "y": job("render")})


def test_deep_schema_reads_share_one_catalog_and_never_call_edits(tmp_path, monkeypatch):
    from contextlib import asynccontextmanager

    (tmp_path / "config.toml").write_text(
        '[modules.vital]\nallow=["edit_preset","compare_presets"]'
    )
    reads = []

    async def catalog(refresh):
        reads.append(refresh)
        return [
            SimpleNamespace(name="edit_preset", inputSchema={"$defs": {"Lfo": {"points": [0, 1]}}}),
            SimpleNamespace(
                name="compare_presets", inputSchema={"properties": {"preset_a": {"type": "string"}}}
            ),
        ]

    @asynccontextmanager
    async def conn(*args):
        yield SimpleNamespace(catalog=catalog, client=SimpleNamespace())

    monkeypatch.setattr(modules, "transport", conn)
    calls = [
        {"describe": "edit_preset#/$defs/Lfo/points/1"},
        {"describe": "@compare#/properties/preset_a"},
    ]
    result, _ = run({"shape": dict(module="vital", calls=calls)})
    assert not result["failed"] and reads == [False]
    assert [row["result"] for row in result["jobs"]["shape"]] == [1, {"type": "string"}]
    assert not (tmp_path / "music").exists()
    with pytest.raises(ValueError, match="allowed"):
        modules.prepare("vital", [{"describe": "delete_preset"}])
    with pytest.raises(ValueError, match="standalone"):
        modules.prepare("vital", [{"describe": "edit_preset", "tool": "edit_preset"}])


@pytest.mark.parametrize("suffix", [".vital", ".SerumPreset", ".vstpreset", ".fxp"])
def test_edit_on_named_copies_then_pass_both_to_comparison(tmp_path, suffix):
    root = tmp_path / "presets"
    root.mkdir()
    preset = root / ("start" + suffix)
    preset.write_text("original")
    (tmp_path / "config.toml").write_text(f"preset_roots=[{json.dumps(str(root))}]")

    class Editor:
        async def call_tool(self, op, args):
            if op == "edit":
                path = Path(args["preset"])
                assert path != preset and path.read_text() == "original"
                path.rename(path.with_name(args["name"] + suffix))
                path.with_name(args["name"] + suffix).write_text(args["name"])
            else:
                assert [Path(x).read_text() for x in args["files"]] == ["env", "lfo"]
            return SimpleNamespace(isError=False, content=[], structuredContent={"ok": True})

    calls = [
        dict(tool="edit", fork_preset="preset", args=dict(preset=str(preset), name=k))
        for k in ("env", "lfo")
    ]
    calls.append(dict(tool="compare", args={"files": ["$file:1", "$file:2"]}))
    rows = asyncio.run(modules.perform(Editor(), {}, calls, 800))
    assert len(rows) == 3 and preset.read_text() == "original"
    assert not rows[-1].get("files")
    assert all(len(row["files"]) == 1 for row in rows[:2])


def test_fork_refuses_untrusted_or_mistyped_inputs(tmp_path):
    from vstudio import handoff

    outside = tmp_path / "secret.vital"
    outside.write_bytes(b"x")
    bank = tmp_path / "bank"
    bank.mkdir()
    (tmp_path / "config.toml").write_text(f"preset_roots=[{json.dumps(str(bank))}]")
    link = bank / "linked.vital"
    link.symlink_to(outside)
    for f in (outside, link, bank / "a.wav"):
        with pytest.raises(ValueError):
            handoff.fork_preset({"file": str(f)}, "file", tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_select_before_truncation_and_preserve_errors():
    class Provider:
        async def call_tool(self, op, args):
            value = (
                "failed to edit" if op == "fail" else ("ignored\n" * 700 + "LFO 2 -> WT position")
            )
            return SimpleNamespace(
                isError=op == "fail",
                content=[SimpleNamespace(type="text", text=value)],
                structuredContent=None,
            )

    calls = [dict(tool=op, select_lines=["lfo", "->"]) for op in ("inspect", "fail")]
    rows = asyncio.run(modules.perform(Provider(), {}, calls, 400))
    assert rows[0]["result"] == dict(selected=["LFO 2 -> WT position"], omitted=700)
    assert rows[1]["result"] == "failed to edit" and rows[1]["error"]
    with pytest.raises(ValueError, match="select_lines"):
        modules.prepare("write", [dict(tool="write", select_lines="abc")])
