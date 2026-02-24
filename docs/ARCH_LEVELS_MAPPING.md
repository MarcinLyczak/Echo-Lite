# ARCH-LEVELS ↔ Echo-Lite mapping

**Purpose.** Echo‑Lite is an operational *public-safe* implementation of the ARCH‑LEVELS idea.
This note makes the correspondence explicit so reviewers and new contributors can see:

- what is already implemented in the repo,
- what is intentionally out of scope for the “Lite” core,
- where future extensions should live.

Paper draft (optional): `papers/ARCH_LEVELS/main.tex`.

## Quick table

| ARCH‑LEVELS level | In the paper (very short) | Where it maps in Echo‑Lite |
|---|---|---|
| 1–2 (worlds, structures) | possibility space + world-structures | **private vault** (original evidence) + the public kit scaffold (`public_kit/`) |
| 3 (relations between structures) | correspondence relations (refinement/simulation/embedding) | **public/private split** + “this excerpt corresponds to that private artefact” via anchors (`public_kit/PUBLIC_PACK/anchors/`) |
| 4 (relation-building operators) | operators that build relations | ledger + hashing tools (`tools/tools/echo_ledger.py`, `tools/tools/echo_msg_hash.py` optional) |
| 5 (configuration operators) | operators over whole configurations | release packaging: PUBLIC_PACK + protocol/spec + CI verification (`scripts/verify_public_pack.sh`) |
| 6 (time, trajectories) | discrete time steps, trajectories τ(t) | `H_t` logs (schema + examples + validators): `tools/spec/*Ht_SCHEMA*`, `tools/examples/*.jsonl`, `tools/tools/echo_ht_validate.py` |
| 7 (feedback transition) | Φ(C,u_t,y_t) → C | minimal operational ritual + step logging (see `tools/spec/ECHO_LITE_SPEC__v0.1__2026-01-29.md`) |
| 8–9 (recursion, hybryds) | history-dependent operators | **Lite subset:** smoothing + hysteresis controller and thrash rule (reporter + simulator): `tools/tools/echo_ht_report.py`, `tools/tools/echo_hysteresis_sim.py` |
| 10–14 (meta‑operators) | intent/ethics/long-horizon/coupling/meta-model | placeholder skeletons for contributors: `tools/tools/meta_operators/` |
| 15–16+ (audit, identity, governance) | differentiation of instances + decentralized oversight | PUBLIC_PACK + governance templates + voting helper: `public_kit/PUBLIC_PACK/governance/`, `tools/tools/echo_vote.py` |

## What Echo‑Lite intentionally does not do (yet)

- It does **not** ship your private evidence. You keep originals outside git.
- It does **not** implement full “Level 16+” multi-agent oversight. It only provides a minimal scaffold (templates + commit‑reveal helper).
- It treats `F2` primarily as a *control* signal. In v0.1 it is often manual/discrete; automatic estimation can exist as an optional helper.

## Suggested reviewer tour

1) Read the public protocol: `public_kit/PUBLIC_PACK/ECHO_LITE__PUBLIC_PROTOCOL__BILINGUAL.md`  
2) Verify integrity: `public_kit/PUBLIC_PACK/LEDGER__sha256.txt` + `FINGERPRINT.txt`  
3) Look at the minimal spec: `tools/spec/ECHO_LITE_SPEC__v0.1__2026-01-29.md`  
4) Run tools on the example log: `tools/examples/ECHO_Ht__seed__*.jsonl`
