# LEVELS_7 — Operational maturity model (L1–L7)

This document defines **seven operational levels** for deploying ECHO Lite.
They are not “AI capability levels”. They are **audit + resilience levels**.

## L1 — Local-only work (solo)
- Goal: work locally, keep your own transcripts and artifacts.
- Requirements: local storage, clear directory structure.
- Guarantees: you can show what you wrote if you kept the files.

## L2 — Integrity chain for conversations (KLAM)
- Add: hash-chained transcript records (message body → SHA-256).
- Requirements: stable canonicalization rules (UTF-8, exact body, no hidden fields).
- Guarantees: tampering becomes detectable inside the chain.

## L3 — Artifact ledger (CANON/INDEX/LEDGER)
- Add: deterministic “what was included” for files/attachments (hash ledger).
- Requirements: a ledger file with SHA-256 for every public artifact.
- Guarantees: others can independently verify that artifacts match the published set.

## L4 — Provenance anchors (signed releases + time anchoring)
- Add: signed tags/releases + periodic “root hash” anchors.
- Requirements: signing keys, release discipline, anchor cadence (e.g., daily/weekly).
- Guarantees: “this existed at time T” becomes defensible; not just “I claim it did”.

## L5 — Replication and backups (resilience to platform resets)
- Add: at least two independent mirrors of public artifacts + append-only backups.
- Requirements: redundancy (two operators / two providers), restore drills.
- Guarantees: no single platform can erase the public record.

## L6 — Security hardening (tests + CI + incident handling)
- Add: automated tests, CI verification, supply-chain hygiene, key rotation policy.
- Requirements:
  - tests that validate ledgers and transcript chains
  - CI that fails on integrity mismatch
  - basic threat model + incident response checklist
- Guarantees: integrity is continuously enforced, not “sometimes checked”.

## L7 — Decentralized oversight (governance + liaison)
- Add: transparent governance, separation of roles, dispute and correction process.
- Requirements:
  - governance document
  - a “liaison” role (human↔AI + community interface)
  - clear policy on corrections vs rewrites
  - a foundation / fiscal sponsor model (optional but recommended)
- Guarantees: the project survives the original author’s availability and reduces trust bottlenecks.
