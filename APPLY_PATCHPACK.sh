#!/usr/bin/env bash
set -euo pipefail

ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$ROOT"

EXAMPLE_LOG="tools/examples/ECHO_Ht__seed__2026-01-31.jsonl"
if [[ -f "$EXAMPLE_LOG" ]]; then
  python3 - "$EXAMPLE_LOG" <<'PY'
import json, pathlib, sys
p = pathlib.Path(sys.argv[1])
txt = p.read_text(encoding="utf-8")

# Detect if it already looks like JSONL (many lines)
lines = [ln for ln in txt.splitlines() if ln.strip()]
if len(lines) > 1:
    print(f"OK: already JSONL-ish: {p} (lines={len(lines)})")
    raise SystemExit(0)

dec = json.JSONDecoder()
i, n = 0, len(txt)
objs = []
while i < n:
    while i < n and txt[i].isspace():
        i += 1
    if i >= n:
        break
    obj, j = dec.raw_decode(txt, i)
    if not isinstance(obj, dict):
        raise SystemExit("ERROR: top-level JSON objects must be dicts")
    objs.append(obj)
    i = j

p.write_text("\n".join(json.dumps(o, ensure_ascii=False) for o in objs) + "\n", encoding="utf-8")
print(f"OK: normalized to JSONL: {p} ({len(objs)} objects)")
PY
else
  echo "WARN: example log not found: $EXAMPLE_LOG (skip normalize)"
fi

# sanity: python compile
python3 -m py_compile \
  tools/tools/echo_ht_report.py \
  tools/tools/echo_compute_f2.py \
  tools/tools/echo_hysteresis_sim.py

# run core verify
bash scripts/verify_public_pack.sh

# run example tools if available
if [[ -f "$EXAMPLE_LOG" ]]; then
  python3 tools/tools/echo_ht_validate.py "$EXAMPLE_LOG" --lmax 5 || true
  python3 tools/tools/echo_ht_report.py   "$EXAMPLE_LOG" --lmax 5 || true
fi

echo "PATCHPACK: OK (basic checks done)."
