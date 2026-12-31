"""The small part of the experiment language that models need at call time."""

import math
from itertools import product
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .audio import phrase
from .config import RATE

Value = Annotated[float, Field(strict=True)] | bool | str


class Model(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False, str_max_length=2048)


class Stage(Model):
    plugin: str
    member: str | None = None
    params: dict[str, Value] = Field(default_factory=dict, max_length=48)
    sweep: dict[str, list[Value]] = Field(default_factory=dict, max_length=8)

    def choices(self):
        for values in product(*self.sweep.values()):
            yield self.model_copy(
                update={
                    "params": self.params | dict(zip(self.sweep, values, strict=True)),
                    "sweep": {},
                }
            )


class Take(Model):
    source: str | None = None
    chain: list[Stage] = Field(default_factory=list, max_length=6)


class Session(Model):
    source: str = "demo"
    takes: list[Take] = Field(min_length=1, max_length=36)
    seconds: float = Field(2, ge=0.5, le=10)
    offset: float = Field(0, ge=0, le=7200)
    bpm: float = Field(140, ge=40, le=300)
    notes: list[tuple[int, float, float, int]] | None = Field(None, min_length=1, max_length=128)
    reference: str | None = None
    bed: str | None = None
    bed_db: float = Field(-6, ge=-30, le=6)
    limit: int = Field(5, ge=1, le=8)
    repeat: bool = False
    audit: bool = False
    blind: bool = True
    inline: bool = True
    fresh: bool = False

    @model_validator(mode="after")
    def validate_plan(self):
        count = 0
        for take in self.takes:
            if (take.source or self.source) == "midi" and not take.chain:
                raise ValueError("MIDI needs an instrument")
            for stage in take.chain:
                if stage.params.keys() & stage.sweep.keys() or not all(stage.sweep.values()):
                    raise ValueError(
                        "Separate fixed and swept parameters and supply nonempty values"
                    )
            count += math.prod(len(v) for s in take.chain for v in s.sweep.values())
        if count > 36:
            raise ValueError(f"{count} combinations exceed 36")
        if self.repeat and not self.blind:
            raise ValueError("Hidden repeat needs blind mode")
        if (min(count, self.limit) + int(self.repeat) + int(bool(self.reference))) * (
            self.seconds + 0.25
        ) > 36:
            raise ValueError("Keep the reel below 36s by reducing seconds or limit")
        if self.notes and not any((t.source or self.source) == "midi" for t in self.takes):
            raise ValueError("Notes require a midi source")
        if self.notes:
            for n, start, length, vel in self.notes:
                if not (
                    0 <= n <= 127
                    and 0 <= start
                    and length > 0
                    and 1 <= vel <= 127
                    and (start + length) * 60 / self.bpm <= self.seconds
                ):
                    raise ValueError("Each MIDI note must be valid and fit in seconds")
        return self

    def expand(self):
        for t in self.takes:
            for chain in product(*(s.choices() for s in t.chain)):
                yield Take(source=t.source or self.source, chain=list(chain))

    @property
    def frames(self):
        return round(self.seconds * RATE)

    def events(self):
        out = []
        for n, b, d, v in self.notes or phrase():
            start = b * 60 / self.bpm
            end = min((b + d) * 60 / self.bpm, self.seconds - 1 / RATE)
            if start < end:
                out.extend([([144, n, v], start), ([128, n, 0], end)])
        return sorted(out, key=lambda x: (x[1], x[0][0]))
