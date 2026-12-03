"""Diff two supplied snapshots of a public offer."""
from __future__ import annotations

FIELDS = ("price", "product", "message")

def changes(before: dict, after: dict) -> dict:
    if not before or not after:
        raise ValueError("both snapshots are required")
    diffs = []
    for field in FIELDS:
        if before.get(field) != after.get(field):
            diffs.append({"field": field, "before": before.get(field), "after": after.get(field)})
    return {"changed": bool(diffs), "diffs": diffs}

def main() -> None:
    print(changes({"price": 10, "product": "Meet", "message": "Fast"}, {"price": 12, "product": "Meet", "message": "Fast"})["changed"])

if __name__ == "__main__":
    main()
