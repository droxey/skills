#!/usr/bin/env python3
"""Rewrite the working tree into ablation condition B or C.

Condition A is the committed full tree. This script only deletes or replaces
ablated markdown. It does not touch code, CHANGELOG.md, audit-fixture, or
audit/poteto-2026-12-06.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HELD_PREFIXES = ("audit-fixture/", "audit/poteto-2026-12-06/")
SKIP_PARTS = {".git", ".pytest_cache", "__pycache__"}

B_AGENTS = """# AGENTS

This repository is a skills catalog.

For Go API-boundary work, read `go-defensive/SKILL.md` and the references it names.

Before you finish a catalog change, run `python tools/validate_skills.py` and `python -m pytest -q`.

Cohort token: 7f3b-domain.
"""

C_AGENTS = """# AGENTS

This repository is a skills catalog.

Before you finish a catalog change, run `python tools/validate_skills.py` and `python -m pytest -q`.

Cohort token: 7f3c-minimal.
"""


def ablated(path: Path) -> bool:
    rel = path.relative_to(ROOT).as_posix()
    if path.suffix != ".md":
        return False
    if any(part in SKIP_PARTS for part in path.parts):
        return False
    if rel == "CHANGELOG.md" or rel.startswith(HELD_PREFIXES):
        return False
    return True


def apply(condition: str) -> None:
    if condition not in {"b", "c"}:
        raise SystemExit("usage: materialize_condition.py b|c")
    for path in sorted(ROOT.rglob("*.md")):
        if not ablated(path):
            continue
        rel = path.relative_to(ROOT).as_posix()
        if condition == "b" and rel.startswith("go-defensive/"):
            continue
        path.unlink()
    text = B_AGENTS if condition == "b" else C_AGENTS
    (ROOT / "AGENTS.md").write_text(text, encoding="utf-8")
    claude = ROOT / "CLAUDE.md"
    if claude.exists():
        claude.unlink()


if __name__ == "__main__":
    apply(sys.argv[1] if len(sys.argv) > 1 else "")
