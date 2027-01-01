"""Versioned, non-executable community extensions. A card is a playable test."""

import json
import re
from pathlib import Path
from typing import Literal

from pydantic import Field, model_validator

from .config import RATE, RUN, SLOT, audio_path, settings
from .plan import Model, Session, Stage, Take

CARDS = Path(__file__).parent / "cards"
SLUG = r"^[a-z0-9][a-z0-9-]{0,59}$"


class Card(Model):
    version: Literal[1]
    id: str = Field(pattern=SLUG)
    plugin: str = Field(pattern=r"^([^/\\]+\.(vst3|component)|@(delay|room|drive|filter))$")
    member: str | None = None
    source: Literal["demo", "drums", "lead", "bed", "midi", "repair"]
    listen_for: str = Field(min_length=10, max_length=280)
    controls: dict[str, str] = Field(min_length=1, max_length=24)
    recipe: dict[str, list[float | bool | str]] = Field(min_length=1, max_length=6)
    helpers: list[str] = Field(default_factory=list, max_length=6)
    tested: str = Field(min_length=3, max_length=150)

    @model_validator(mode="after")
    def check(self):
        if any(not re.fullmatch(SLUG, helper) for helper in self.helpers):
            raise ValueError("Use module names, not executable paths")
        if not self.recipe.keys() <= self.controls.keys():
            raise ValueError("Document each recipe knob in controls")
        if len({t.model_dump_json() for t in self.session().expand()}) < 2:
            raise ValueError("Include at least two takes")
        return self

    def session(self):
        stage = Stage(plugin=self.plugin, member=self.member, sweep=self.recipe)
        takes = [Take(chain=[stage])]
        if self.source != "midi":
            takes.insert(0, Take())
        return Session(source=self.source, takes=takes)


def read_card(path):
    card = Card.model_validate_json(path.read_text(encoding="utf-8"))
    if card.id != path.stem:
        raise ValueError("Match the card filename and id")
    return card


def cards():
    paths = [CARDS] + [Path(p).expanduser() for p in settings().get("card_dirs", [])]
    result = {}
    for root in paths:
        for file in sorted(root.glob("*.json")):
            card = read_card(file)
            if card.id in result:
                raise ValueError(f"Duplicate profile: {card.id}")
            result[card.id] = card
    return result


def session(profile=None, **kwargs):
    if profile:
        if not re.fullmatch(SLUG, profile) or profile not in cards():
            raise ValueError("Unknown profile, use discover")
        if kwargs.get("takes") is not None:
            raise ValueError("Use either profile or takes")
        base = cards()[profile].session()
        kwargs["takes"] = base.takes
        kwargs["source"] = kwargs.get("source") or base.source
    elif not kwargs.get("source"):
        kwargs["source"] = "demo"
    if kwargs.get("takes") is None:
        kwargs["takes"] = [{}]
    if kwargs.get("seconds") is None:
        kwargs.pop("seconds", None)
        if re.fullmatch(RUN + ":" + SLOT, kwargs["source"]):
            import soundfile as sf

            kwargs["seconds"] = sf.info(audio_path(kwargs["source"])).frames / RATE
    return Session.model_validate(kwargs)


def scaffold(plugin):
    slug = re.sub("[^a-z0-9]+", "-", Path(plugin).stem.lower()).strip("-")
    return json.dumps(
        dict(
            version=1,
            id=slug,
            plugin=plugin,
            source="demo",
            listen_for="Describe one audible change",
            controls={"replace_me": "unit and useful range"},
            recipe={"replace_me": [0.2, 0.7]},
            tested="unverified",
        ),
        indent=2,
    )
