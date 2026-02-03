# ECHO_LITE_TOOLS v0.1.4

Minimal tools for an **Echo‑Lite** workflow:

- validate an `H_t` session log (JSONL)
- produce a compact session report (F2 / L_t / thrash + hysteresis heuristics)
- generate & verify a SHA‑256 ledger (`LEDGER__sha256.txt`)
- redaction helper (emails / phone numbers)
- **stack pack** helper: build a public, redacted excerpt + hash anchors (optional)
- commit‑reveal voting helper (transport‑agnostic, optional)

> This repository is meant to be **public**. It does **not** contain private evidence (PDF/NDA/exports). Keep your
> private materials in a separate vault directory and publish only code + specs + synthetic examples + (optionally)
> hash anchors.

## Docs
- Public levels (L0–L5): `docs/LEVELS_PUBLIC.md`
- Publishing safely: `docs/PUBLISHING_GUIDE.md`
- No-terminal AutoLog (in chat): `docs/AUTOLOG_IN_CHAT.md`
- Stacking algorithm: `docs/STACKING_ALGORITHM.md`
- Hash chaining (optional): `docs/HASHING_METHOD.md`
- Spec (EN): `spec/ECHO_LITE_SPEC__v0.1__2026-01-29.md`
- Spec (PL): `spec/ECHO_LITE_SPEC__v0.1__2026-01-29.pl.md`

## Quickstart (10 minutes)

```bash
# 1) validate + report an example H_t log
python3 tools/echo_ht_validate.py examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5
python3 tools/echo_ht_report.py    examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5

# 2) create & verify a ledger for the repo
python3 tools/echo_ledger.py make . --out ledger/LEDGER__sha256.txt
python3 tools/echo_ledger.py verify ledger/LEDGER__sha256.txt --root .
```

## No-terminal mode (just chat)

If you don't want to run commands, you can still use Echo‑Lite by asking the assistant to emit **one** append line after each response.

- Paste the starter prompt from `docs/AUTOLOG_IN_CHAT.md` (or `examples/autolog_prompt.txt`).
- Chat normally; after each assistant message you should see: `HT_APPEND {...}`.
- Say `EXPORT_HT` to get a ready-to-save JSONL (`Ht.jsonl`).

## Redaction

```bash
python3 tools/redact.py input.txt > output.txt
```

## Stack pack (share an excerpt without sharing the whole vault)

```bash
python3 tools/echo_stack.py make --in transcript.txt --out stacks --name demo_review --no-raw
```

## Optional: hash‑chain an H_t log

```bash
python3 tools/echo_msg_hash.py chain --in examples/ECHO_Ht__seed__2026-01-31.jsonl --out /tmp/hashed.jsonl
```

## License
MIT (see `LICENSE`).

---

Polish README: `README.pl.md`


## NEW in v0.1.4: echo_sync.py

- `tools/echo_sync.py` verifies WORK + CANON and can create a new immutable CANON snapshot.
- Docs: `docs/ECHO_SYNC.md`
