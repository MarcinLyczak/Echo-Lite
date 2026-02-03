# Echo (open) — one‑pager (how to explain it without hype)

**Echo** is a way to keep long projects with LLMs from depending on platform mood swings:
memory drift, resets, model swaps, A/B tests, and “weird” behaviour.

## Problem
- The model “remembers” sometimes and forgets other times.
- Answers can be consistent one day and drift the next.
- The platform can change without warning.

## Echo solution
1) **Vault:** truth lives in artefacts (files), not in “chat memory”.
2) **`H_t` log:** each interaction is a record (time, input, output, sources).
3) **Level `L_t`:** a small set of rigour levels (from facts to artefact generation).
4) **`F2` + hysteresis:** levels change slowly based on trajectory quality (no flicker).
5) **Hash/ledger:** key files and outcomes are anchored with hashes (integrity).

## What it is *not*
- Not an “AI person”.
- Not “memory magic”.
- Not a law‑evasion scheme.

## How others can help (without your private data)
- implement the log schema & validators,
- improve ledger/redaction tooling,
- add synthetic test logs,
- documentation & UX.

**Minimal core:** see `ECHO_LITE_SPEC__v0.1`.
