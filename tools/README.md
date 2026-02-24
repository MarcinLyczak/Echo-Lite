# ECHO_LITE_TOOLS v0.1.5

Minimal CLI tools for an **Echo‑Lite** workflow (public‑safe, no external deps).

- validate an `H_t` session log (JSONL)
- produce a compact session report (`F2` / `L_t` / thrash + basic hysteresis heuristics)
  - optional: `--apply` suggested `L_t` back into the log (writes a new file)
- optional: compute a suggested `F2` series
- hysteresis simulator (toy)
- create & verify a SHA‑256 ledger (`LEDGER__sha256.txt`)
- redaction helper (emails / phone numbers)
- **stack pack** helper: build a public, redacted excerpt + hash anchors (optional)
- commit‑reveal voting helper (transport‑agnostic, optional)
- `echo_sync` helper (verify WORK + create immutable CANON snapshots)

> This repository is meant to be **public**. It does **not** contain private evidence (PDF/NDA/exports/IDs).
> Keep private materials in a separate vault directory and publish only code + specs + synthetic examples + (optionally)
> hash anchors.

## Docs
- Public levels (L0–L5): `docs/LEVELS_PUBLIC.md`
- Publishing safely: `docs/PUBLISHING_GUIDE.md`
- No-terminal AutoLog (in chat): `docs/AUTOLOG_IN_CHAT.md`
- Stacking algorithm: `docs/STACKING_ALGORITHM.md`
- Hash chaining (optional): `docs/HASHING_METHOD.md`
- `echo_sync` workflow: `docs/ECHO_SYNC.md`
- Spec (EN): `spec/ECHO_LITE_SPEC__v0.1__2026-01-29.md`
- Spec (PL): `spec/ECHO_LITE_SPEC__v0.1__2026-01-29.pl.md`

## Quickstart (repo root)

```bash
# validate + report an example H_t log
python3 tools/tools/echo_ht_validate.py tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5
python3 tools/tools/echo_ht_report.py   tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5

# optional: suggested F2 series
python3 tools/tools/echo_compute_f2.py  tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --window 10 --json

# optional: hysteresis simulator
python3 tools/tools/echo_hysteresis_sim.py --signal convergent --steps 20 --plot
```

## No-terminal mode (just chat)

If you don't want to run commands, you can still use Echo‑Lite by asking the assistant to emit **one** append line after each response.

- Paste the starter prompt from `docs/AUTOLOG_IN_CHAT.md` (or `examples/autolog_prompt.txt`).
- Chat normally; after each assistant message you should see: `HT_APPEND {...}`.
- Say `EXPORT_HT` to get a ready-to-save JSONL (`Ht.jsonl`).

## Redaction

```bash
python3 tools/tools/redact.py input.txt > output.txt
```

## Stack pack (share an excerpt without sharing the whole vault)

```bash
python3 tools/tools/echo_stack.py make --in transcript.txt --out stacks --name demo_review --no-raw
```

## Optional: hash‑chain an H_t log

```bash
python3 tools/tools/echo_msg_hash.py chain --in tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --out /tmp/hashed.jsonl
```

## Optional: ledger for a directory

```bash
python3 tools/tools/echo_ledger.py make . --out /tmp/LEDGER__sha256.txt
python3 tools/tools/echo_ledger.py verify /tmp/LEDGER__sha256.txt --root .
```

## License
MIT (see `LICENSE`).

---

Polish README: `README.pl.md`
