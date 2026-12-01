"""Propose a sequence from a closed set.

Six-sided geometric attention. Not a dense transformer.
Five operator faces. The sixth face is the order that already transferred.
A proposal attends across the six faces and emits one sequence.
An order that has already appeared twice is refused, unless it transferred.
The set of primitives stays closed. Fail-open.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
STORE = ROOT / "data" / "commons" / "ops.jsonl"
OPS = ("reverse", "complement", "codon", "length", "count")
TRANSFERRED = ["reverse", "complement", "codon", "length"]


def _recent(n: int = 32) -> list[list]:
    try:
        if not STORE.exists():
            return []
        lines = [ln for ln in STORE.read_text(encoding="utf-8").splitlines() if ln.strip()]
        out = []
        for ln in lines[-n:]:
            try:
                ops = json.loads(ln).get("ops")
                if ops:
                    out.append(ops)
            except json.JSONDecodeError:
                continue
        return out
    except Exception:
        return []


def _counts(recent: list[list]) -> dict:
    c = {}
    for ops in recent:
        key = tuple(ops)
        c[key] = c.get(key, 0) + 1
    return c


def _faces() -> list[list]:
    """Six faces. First is the transferred order. Then five rotations."""
    faces = [TRANSFERRED]
    for i in range(len(OPS)):
        faces.append([OPS[(i + j) % len(OPS)] for j in range(4)])
    return faces[:6]


def propose() -> dict:
    """Attend across six faces. Prefer the transferred. Refuse zeros twice-seen."""
    recent = _recent()
    counts = _counts(recent)
    faces = _faces()
    ops = None
    for face in faces:
        if face == TRANSFERRED:
            ops = face
            break
        if counts.get(tuple(face), 0) >= 2:
            continue
        ops = face
        break
    if ops is None:
        rec = {
            "source": "one-mind",
            "ops": None,
            "set": list(OPS),
            "repeat": True,
            "reason": "repeat_refuse",
            "attention": "six-sided",
        }
    else:
        rec = {
            "source": "one-mind",
            "ops": ops,
            "set": list(OPS),
            "repeat": False,
            "length": len(ops),
            "attention": "six-sided",
            "preferred": ops == TRANSFERRED,
            "weight": 1.0 if ops == TRANSFERRED else 0.0,
        }
    try:
        STORE.parent.mkdir(parents=True, exist_ok=True)
        with STORE.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
    except Exception:
        pass
    return rec
