# GOVERNANCE — Minimal roles for continuity

## Roles (separation of duties)
- Maintainers: code review and merges
- Release Manager: tags/releases, signing, integrity checks
- Time-Anchor Operator(s): produce periodic anchors, publish root hashes
- Infra Operator(s): mirrors, backups, restore drills
- Liaison (human↔AI): translates needs between users, contributors, and AI workflows

## Foundation / fiscal sponsor (recommended for L7)
Purpose:
- hold infrastructure costs (mirrors, backups)
- fund security audits and maintenance
- provide continuity if individuals drop out

## Corrections policy
- corrections are additive (new release / new ledger entry),
  never silent rewrites of history
- public changelog for anything that affects verification
