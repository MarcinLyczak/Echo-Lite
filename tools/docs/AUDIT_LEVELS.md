## Levels (audit progress)

`L_t` is required in every `H_t` record.

Think of `L_t` as a **process/maturity level** (not “confidence”, not “truth score”): it should go up as you adopt stronger *auditability* practices for your log, build, or workflow.

Echo‑Lite’s schema allows `L_t` in **0–15**. In practice, many workflows use a smaller “user-facing” scale. This document proposes a pragmatic **0–7** ladder.

### Suggested ladder (0–7)

| Level | What you can reasonably claim | Typical practices (examples) |
|---:|---|---|
| 0 | “I wrote something down.” | Unstructured notes, no stable identifiers. |
| 1 | “Structured log exists.” | JSONL `H_t` with required fields (`t`, `timestamp`, `mode`, `L_t`). Basic hygiene: monotonic `t`, ISO timestamps, no guessing. |
| 2 | “Replayable context.” | Add *minimal* content pointers: short redacted `notes`, or `w_t`/`y_t` when safe. Run `echo_ht_validate` occasionally. |
| 3 | “Tamper‑evident chain.” | Add optional EchoHash v1 fields (`payload_sha256`, `context_sha256`, `msg_sha256`, `prev`). Verify with tooling before sharing. |
| 4 | “Signed snapshot.” | Periodic signing of log snapshots / ledgers (offline key, rotation, separation of duties). Store signature alongside the artifact. |
| 5 | “Independent verification possible.” | Clear retention policy + review workflow; publish hashes/ledgers for third parties; follow enterprise log management practices. |
| 6 | “Public transparency / witness.” | Append commitments to an append‑only transparency log (e.g., Rekor) or use a CT‑style witness so others can check inclusion proofs. |
| 7 | “Supply‑chain aligned maturity.” | Provenance attestations, reproducible builds where possible, SLSA-aligned practices for build + release, documented incident response for audit failures. |

> Notes:
> - Levels are **incrementally adoptable**. You can mix practices; pick the *lowest* level that is consistently true.
> - If your tooling uses `--lmax 5` by default, set `--lmax 7` when you adopt the full 0–7 ladder.

### References / inspiration

- SLSA security levels: https://slsa.dev/spec/v1.0/levels
- RFC 6962 (Certificate Transparency): https://www.rfc-editor.org/rfc/rfc6962.html
- Sigstore Rekor transparency log: https://docs.sigstore.dev/logging/overview/
- NIST SP 800‑92 (log management): https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-92.pdf
