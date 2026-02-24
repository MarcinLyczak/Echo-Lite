# DEPLOYMENT — What you need for real-world rollout

If you want L4+ (public defensibility), you need operational discipline.

## Minimum for L4
- signed release tags (or signed release artifacts)
- periodic root-hash anchoring (daily/weekly)
- a documented canonicalization rule for hashing

## Minimum for L5
- two independent mirrors (different operators and/or providers)
- append-only backups
- restore drill (prove you can recover)

## Minimum for L6
- CI that validates:
  - ledger hashes
  - transcript-chain continuity
- dependency hygiene (pin versions, review changes)
- key management:
  - key rotation procedure
  - revocation / incident steps

## “Time change” handling
- record anchor timestamps in multiple places (release + mirror)
- monitor clock drift where anchors are produced
- do not rely on a single time source for “truth”
