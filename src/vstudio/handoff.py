"""Exchange staged media between explicit, ordered provider calls."""

import base64
import io
import re
import shutil
from pathlib import Path

from .config import workspace

PRESETS = {".vital", ".serumpreset", ".vstpreset", ".fxp"}
MEDIA = PRESETS | {
    ".wav",
    ".mid",
    ".midi",
    ".musicxml",
    ".mxl",
    ".flac",
    ".mp3",
    ".aif",
    ".aiff",
    ".ogg",
}
LINK = re.compile(r"\$(?:file:|from:([^:]+):)([1-9][0-9]{0,2})(?::([1-9][0-9]{0,2}))?")


def transform(value, replace):
    if isinstance(value, dict):
        return {k: transform(v, replace) for k, v in value.items()}
    if isinstance(value, list):
        return [transform(v, replace) for v in value]
    if not isinstance(value, str) or not value.startswith(("$from:", "$file:")):
        return value
    match = LINK.fullmatch(value)
    if not match:
        raise ValueError("Use $file:call[:index] or $from:job:call[:index]")
    job, call, index = match.groups()
    return replace(job, int(call), int(index) if index else None)


def dependencies(calls, counts):
    """Validate local indices and cross-job links before any DAW action."""
    needs = set()

    def check(job, step, index):
        if index and index > 36:
            raise ValueError("Select one of the first 36 staged files")
        if job is not None:
            if job not in counts or step > counts[job]:
                raise ValueError("Reference a valid source job and call")
            needs.add(job)
        elif step > available:
            raise ValueError("$file must reference an earlier call")

    available = 0
    for c in calls or []:
        transform(c.get("args", {}), check)
        available += 1
    return needs


def inline_wav(encoded, target):
    """Store only an audio payload, never a path from a text reply."""
    import soundfile as sf

    if not isinstance(encoded, str) or len(encoded) > 64 * 1024**2:
        raise ValueError("Use an inline WAV up to 48 MiB or write a file to $out")
    decoded = base64.b64decode(encoded, validate=True)
    if decoded[:4] not in (b"RIFF", b"RF64") or decoded[8:12] != b"WAVE":
        raise ValueError("Invalid WAV payload")
    meta = sf.info(io.BytesIO(decoded))
    if not meta.frames or meta.channels not in (1, 2) or not 8000 <= meta.samplerate <= 192000:
        raise ValueError("Use a nonempty mono or stereo WAV at 8–192 kHz")
    with target.open("xb") as file:
        file.write(decoded)


def collect(out):
    """Ignore paths in provider text, symlinks and copies of incoming media."""
    if out.resolve() != out:
        raise ValueError("Unexpected provider directory")
    return sorted(
        str(p)
        for p in out.rglob("*")
        if p.suffix.lower() in MEDIA
        and p.is_file()
        and p.resolve() == p
        and p.relative_to(out).parts[0] != ".inputs"
    )


def materialize(args, out, rows, prior):
    copies = {}

    def copy(job, step, index):
        history = rows if job is None else prior[job]
        if step > len(history) or history[step - 1]["error"]:
            raise ValueError("Missing or failed source call")
        row = history[step - 1]
        files = row.get("files", row["sources"])
        if index is None and len(files) != 1:
            raise ValueError(
                f"Source call {step} produced {len(files)} files. Specify a file index when there are several."
            )
        index = index or 1
        if index > len(files):
            raise ValueError(f"No file {index} from call {step}")
        source = Path(files[index - 1])
        if source in copies:
            return copies[source]
        if (
            not source.is_relative_to(workspace() / "imports")
            or source.resolve() != source
            or not source.is_file()
            or source.suffix.lower() not in MEDIA
        ):
            raise ValueError("Use a staged music file")
        folder = out / ".inputs"
        folder.mkdir(mode=0o700, exist_ok=True)
        dest = folder / f"{len(copies) + 1}{source.suffix}"
        shutil.copyfile(source, dest)
        copies[source] = str(dest)
        return copies[source]

    return transform(args, copy)


def fork_preset(args, field, out):
    """Give an in-place preset editor its own copy, never the source file."""
    from .config import settings

    value = args.get(field)
    if not isinstance(value, str) or not value:
        raise ValueError("fork_preset needs a preset path in the named argument")
    source = Path(value).expanduser().resolve()
    configured = settings().get("preset_roots", [])
    if not isinstance(configured, list) or any(
        not isinstance(r, str) or not Path(r).expanduser().is_absolute() for r in configured
    ):
        raise ValueError("preset_roots must be an array of absolute directories")
    roots = [out / ".inputs", *(Path(r).expanduser().resolve() for r in configured)]
    if not any(source.is_relative_to(root) for root in roots):
        raise ValueError("Use a staged preset or a file under preset_roots")
    if not source.is_file() or source.suffix.lower() not in PRESETS:
        raise ValueError("Expected a supported preset file")
    dest = out / "variant" / ("base" + source.suffix)
    dest.parent.mkdir(mode=0o700)
    shutil.copyfile(source, dest)
    return args | {field: str(dest)}
