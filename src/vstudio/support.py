"""Publish evidence separately from configuration. Inspection never starts a provider."""

import json
from pathlib import Path

from . import compatibility, registry

CHECKS = Path(__file__).with_name("provider_checks.json")


def profiles():
    catalog = registry.registry()
    checked = json.loads(CHECKS.read_text(encoding="utf-8"))
    if unknown := checked.keys() - catalog.keys():
        raise ValueError(f"Unknown provider check IDs: {sorted(unknown)}")
    return [
        dict(
            id=key,
            product=row["product"],
            family=row["family"],
            provider=row["provider"],
            url=row["url"],
            aliases=row["bindings"],
            **({"fixed": row["fixed"]} if "fixed" in row else {}),
            **checked.get(key, {"level": "mapped" if row["bindings"] else "discovery"}),
        )
        for key, row in catalog.items()
    ]


def report(query=""):
    """Use the same public test records for the CLI, web explorer and support tables."""
    terms = query.casefold().split()
    rows = [
        p
        for p in profiles()
        if all(t in json.dumps(p, ensure_ascii=False).casefold() for t in terms)
    ]
    return {"plugins": compatibility.index(query), "profiles": rows}
