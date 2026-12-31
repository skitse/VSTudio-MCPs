"""Trusted launch configuration lives outside the project and model inputs."""

import os
import re
import tomllib
from pathlib import Path

RATE = 44100
RUN = r"[0-9a-f]{16}"
SLOT = r"[A-Z]{1,2}"


def settings():
    path = Path(os.getenv("VSTUDIO_CONFIG", "~/.config/vstudio-mcps/config.toml")).expanduser()
    return tomllib.loads(path.read_text()) if path.is_file() else {}


def workspace():
    root = Path(os.getenv("VSTUDIO_HOME", "~/.local/share/vstudio-mcps")).expanduser().resolve()
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    return root


def run_dir(run):
    if not re.fullmatch(RUN, run):
        raise ValueError("Expected a 16-character run ID")
    return workspace() / run


def audio_path(value):
    if re.fullmatch(RUN + ":" + SLOT, value):
        run, letter = value.split(":")
        value = run_dir(run) / (letter + ".wav")
    p = Path(value).expanduser().resolve()
    roots = [
        workspace(),
        *(Path(x).expanduser().resolve() for x in settings().get("audio_roots", [])),
    ]
    if not any(p.is_relative_to(root) for root in roots):
        raise ValueError("Outside audio_roots. Configure trusted input directories first.")
    if not p.is_file() or p.suffix.lower() not in {
        ".wav",
        ".flac",
        ".mp3",
        ".aiff",
        ".aif",
        ".ogg",
    }:
        raise ValueError("Expected local audio, built-in demo, or run_id:letter")
    return p
