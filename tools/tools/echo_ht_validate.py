#!/usr/bin/env python3
"""Echo-Lite: validate H_t JSONL log (v0.1).

Design goals:
- zero external deps
- strict enough to catch drift/garbage early

Exit codes:
- 0: OK
- 2: validation errors
- 3: file/parse errors
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ALLOWED_MODES = {"VAULT", "LEGAL", "DRAFT", "RESEARCH", "TECH", "OTHER"}
ALLOWED_CLAIM_KINDS = {"WYNIKA", "PRAWDOPODOBNE", "BRAKI"}
HEX64_RE = re.compile(r"^[a-fA-F0-9]{64}$")


@dataclass
class Issue:
    line_no: int
    level: str  # ERROR/WARN
    msg: str


def _is_str_list(x: Any) -> bool:
    return isinstance(x, list) and all(isinstance(i, str) for i in x)


def validate_entry(obj: Dict[str, Any], line_no: int, lmax: int) -> List[Issue]:
    issues: List[Issue] = []

    def err(m: str) -> None:
        issues.append(Issue(line_no, "ERROR", m))

    def warn(m: str) -> None:
        issues.append(Issue(line_no, "WARN", m))

    # required fields
    for k in ("t", "timestamp", "w_t", "y_t", "mode", "L_t"):
        if k not in obj:
            err(f"missing required field: {k}")

    # basic types
    if "t" in obj and not isinstance(obj["t"], int):
        err("t must be integer")
    if "t" in obj and isinstance(obj["t"], int) and obj["t"] < 0:
        err("t must be >= 0")

    if "timestamp" in obj and not isinstance(obj["timestamp"], str):
        err("timestamp must be string")

    if "w_t" in obj and not isinstance(obj["w_t"], str):
        err("w_t must be string")

    if "y_t" in obj and not isinstance(obj["y_t"], str):
        err("y_t must be string")

    if "mode" in obj:
        if not isinstance(obj["mode"], str):
            err("mode must be string")
        elif obj["mode"] not in ALLOWED_MODES:
            err(f"mode must be one of {sorted(ALLOWED_MODES)}")

    if "L_t" in obj:
        if not isinstance(obj["L_t"], int):
            err("L_t must be integer")
        else:
            if obj["L_t"] < 0:
                err("L_t must be >= 0")
            # schema allows up to 15; Echo-Lite runtime often uses lmax=5
            if obj["L_t"] > 15:
                err("L_t must be <= 15 (schema)")
            if obj["L_t"] > lmax:
                warn(f"L_t={obj['L_t']} exceeds Echo-Lite L_max={lmax} (allowed by schema, but outside Lite policy)")

    # optional fields
    if "model_id" in obj and not isinstance(obj["model_id"], str):
        err("model_id must be string")

    if "sources" in obj and not _is_str_list(obj["sources"]):
        err("sources must be array of strings")

    if "claims" in obj:
        claims = obj["claims"]
        if not isinstance(claims, list):
            err("claims must be array")
        else:
            for i, c in enumerate(claims):
                if not isinstance(c, dict):
                    err(f"claims[{i}] must be object")
                    continue
                if "kind" not in c or "text" not in c:
                    err(f"claims[{i}] must include kind and text")
                    continue
                if c.get("kind") not in ALLOWED_CLAIM_KINDS:
                    err(f"claims[{i}].kind must be one of {sorted(ALLOWED_CLAIM_KINDS)}")
                if not isinstance(c.get("text"), str):
                    err(f"claims[{i}].text must be string")
                if "evidence" in c and not _is_str_list(c["evidence"]):
                    err(f"claims[{i}].evidence must be array of strings")

    if "F1" in obj:
        if obj["F1"] not in (0, 1):
            err("F1 must be 0 or 1")

    if "F2" in obj:
        f2 = obj["F2"]
        if not isinstance(f2, (int, float)):
            err("F2 must be number")
        else:
            if f2 < 0.0 or f2 > 1.0:
                err("F2 must be in [0,1]")

    if "hash_y" in obj:
        hy = obj["hash_y"]
        if not isinstance(hy, str) or not HEX64_RE.match(hy):
            err("hash_y must be 64 hex chars")

    if "notes" in obj and not isinstance(obj["notes"], str):
        err("notes must be string")

    # additionalProperties=false in schema — here only warn (to avoid breaking future extensions)
    allowed = {"t","timestamp","w_t","y_t","mode","L_t","model_id","sources","claims","F1","F2","hash_y","notes"}
    extra = sorted(set(obj.keys()) - allowed)
    if extra:
        warn(f"extra fields not in v0.1 schema: {extra}")

    return issues


def load_jsonl(path: Path) -> Tuple[List[Dict[str, Any]], List[Issue]]:
    issues: List[Issue] = []
    rows: List[Dict[str, Any]] = []

    try:
        txt = path.read_text(encoding="utf-8")
    except Exception as e:
        return [], [Issue(0, "ERROR", f"cannot read file: {e}")]

    for idx, line in enumerate(txt.splitlines(), start=1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except Exception as e:
            issues.append(Issue(idx, "ERROR", f"invalid JSON: {e}"))
            continue
        if not isinstance(obj, dict):
            issues.append(Issue(idx, "ERROR", "top-level JSON must be object"))
            continue
        rows.append(obj)

    return rows, issues


def check_sequence(rows: List[Dict[str, Any]]) -> List[Issue]:
    issues: List[Issue] = []
    ts: List[Tuple[int,int]] = []  # (lineNo, t)
    for line_no, obj in enumerate(rows, start=1):
        if isinstance(obj.get("t"), int):
            ts.append((line_no, obj["t"]))
    if not ts:
        return issues

    # duplicates
    seen = {}
    for ln, t in ts:
        if t in seen:
            issues.append(Issue(ln, "ERROR", f"duplicate t value: {t} (previous at line {seen[t]})"))
        else:
            seen[t] = ln

    # gaps / monotonic
    sorted_ts = sorted(ts, key=lambda x: x[1])
    min_t = sorted_ts[0][1]
    max_t = sorted_ts[-1][1]
    expected = set(range(min_t, max_t + 1))
    missing = sorted(expected - set(t for _, t in sorted_ts))
    if missing:
        issues.append(Issue(0, "WARN", f"t sequence has gaps: missing {missing[:20]}{' ...' if len(missing)>20 else ''}"))

    return issues


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("log", type=str, help="H_t log as JSONL")
    ap.add_argument("--lmax", type=int, default=5, help="Echo-Lite L_max policy (default: 5)")
    args = ap.parse_args()

    path = Path(args.log)
    rows, issues = load_jsonl(path)
    if issues and any(i.level == "ERROR" for i in issues):
        for i in issues:
            print(f"[{i.level}] line {i.line_no}: {i.msg}")
        return 3

    all_issues: List[Issue] = []
    for idx, obj in enumerate(rows, start=1):
        all_issues.extend(validate_entry(obj, idx, args.lmax))

    all_issues.extend(check_sequence(rows))

    errs = [i for i in all_issues if i.level == "ERROR"]
    warns = [i for i in all_issues if i.level == "WARN"]

    for i in errs + warns:
        ln = i.line_no if i.line_no else "-"
        print(f"[{i.level}] line {ln}: {i.msg}")

    print(f"\nSummary: {len(rows)} entries | {len(errs)} errors | {len(warns)} warnings")

    return 0 if not errs else 2


if __name__ == "__main__":
    raise SystemExit(main())
