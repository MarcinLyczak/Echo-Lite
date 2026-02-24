#!/usr/bin/env python3
"""Echo-Lite: produce a privacy-first 'recall' view of an H_t log.

Goal: help you quickly rehydrate context (e.g., paste into a new chat)
without dumping sensitive raw content by default.

Defaults:
- shows last N entries (by t)
- includes only: t, timestamp, mode, L_t, notes (if present)
- does NOT print w_t / y_t unless you pass --include-content

Usage:
  python3 tools/tools/echo_recall.py Ht.jsonl --last 20
  python3 tools/tools/echo_recall.py Ht.jsonl --last 50 --json
  python3 tools/tools/echo_recall.py Ht.jsonl --include-content --last 10

Exit codes:
- 0: OK
- 2: no steps parsed
- 3: file/parse error
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

__version__ = "0.1.0"


def iter_json_objects(text: str) -> Iterable[Dict[str, Any]]:
    dec = json.JSONDecoder()
    i = 0
    n = len(text)
    while i < n:
        while i < n and text[i].isspace():
            i += 1
        if i >= n:
            break
        obj, j = dec.raw_decode(text, i)
        if isinstance(obj, dict):
            yield obj
        i = j


def load_rows(path: Path) -> List[Dict[str, Any]]:
    txt = path.read_text(encoding="utf-8", errors="replace")
    return list(iter_json_objects(txt))


def safe_get_str(obj: Dict[str, Any], key: str) -> Optional[str]:
    v = obj.get(key)
    return v if isinstance(v, str) else None


def safe_get_int(obj: Dict[str, Any], key: str) -> Optional[int]:
    v = obj.get(key)
    return v if isinstance(v, int) else None


def select_fields(
    obj: Dict[str, Any],
    include_content: bool,
) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for k in ("t", "timestamp", "mode", "L_t", "role", "turn"):
        v = obj.get(k)
        if v is None:
            continue
        if k in ("t", "L_t", "turn") and not isinstance(v, int):
            continue
        if k in ("timestamp", "mode", "role") and not isinstance(v, str):
            continue
        out[k] = v

    notes = safe_get_str(obj, "notes")
    if notes:
        out["notes"] = notes

    if include_content:
        w = safe_get_str(obj, "w_t")
        y = safe_get_str(obj, "y_t")
        if w is not None:
            out["w_t"] = w
        if y is not None:
            out["y_t"] = y

    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("log", type=str, help="H_t log as JSONL / concatenated JSON")
    ap.add_argument("--last", type=int, default=20, help="How many most recent entries to show (default: 20)")
    ap.add_argument("--include-content", action="store_true", help="Include w_t/y_t (may be sensitive)")
    ap.add_argument("--json", action="store_true", help="Output JSON instead of text")
    args = ap.parse_args()

    try:
        rows = load_rows(Path(args.log))
    except Exception as e:
        print(f"ERROR: failed to read/parse: {e}")
        return 3

    # filter to objects with required minimal fields
    steps: List[Dict[str, Any]] = []
    for obj in rows:
        if isinstance(obj.get("t"), int) and isinstance(obj.get("L_t"), int):
            steps.append(obj)

    if not steps:
        print("ERROR: no valid steps parsed (need at least {t:int, L_t:int}).")
        return 2

    steps.sort(key=lambda o: o.get("t", 0))
    tail = steps[-max(1, args.last) :]

    selected = [select_fields(o, include_content=args.include_content) for o in tail]

    if args.json:
        print(json.dumps(selected, ensure_ascii=False, indent=2))
        return 0

    # text view
    for o in selected:
        t = o.get("t")
        ts = o.get("timestamp", "")
        mode = o.get("mode", "")
        L = o.get("L_t")
        role = o.get("role", "")
        turn = o.get("turn", "")
        header = f"t={t}  L_t={L}"
        if turn != "":
            header += f"  turn={turn}"
        if role:
            header += f"  role={role}"
        if mode:
            header += f"  mode={mode}"
        if ts:
            header += f"  ts={ts}"
        print(header)
        if "notes" in o:
            print(f"  notes: {o['notes']}")
        if args.include_content:
            if "w_t" in o:
                print(f"  w_t: {o['w_t']}")
            if "y_t" in o:
                print(f"  y_t: {o['y_t']}")
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
