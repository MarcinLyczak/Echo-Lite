# Echo — task list (so others can contribute without your private data)

## Rule
Contributions must be possible **without access to private conversations or documents**.

### A) Core (most important)
- [ ] CLI: load an `H_t` log (JSON/CSV) → compute basic F2 metrics (heuristics).
- [ ] Hysteresis implementation: θ_up/θ_down + smoothing (EMA or moving average).
- [ ] Ledger generator: SHA‑256 for a package directory → `LEDGER__sha256.txt`.

### B) UX (make it understandable)
- [ ] “Quickstart”: 10 minutes to first validated log.
- [ ] Template: `session.md` (goal, mode, sources, outcome).

### C) Safety & privacy
- [ ] Redaction tool (emails, phone numbers, identifiers).
- [ ] Publishing checklist: what is safe to publish vs what must stay private.

### D) Tests
- [ ] Synthetic logs for validation: drift, contradictions, thrash.
