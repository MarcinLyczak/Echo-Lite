# Echo‑Lite v0.1 — minimal core

**Goal:** a working Echo core with no budget: no server, no GPU, no “pretty words”.
This is an **operational protocol**, not a manifesto.

Formal source (draft): ARCH‑LEVELS — `H_t` log, filters F1/F2, level variable `L_t`, hysteresis.

---

## 0) Principle
**Truth lives in artefacts (files + index + hashes), not in “chat memory”.**

---

## 1) Objects (minimum)

### 1.1 History log `H_t`
Each interaction step is a record with at least:
- `t` (step counter)
- `timestamp` (UTC or local + timezone)
- `w_t` (user input)
- `y_t` (system output)
- `mode` (e.g. VAULT / LEGAL / DRAFT / RESEARCH / TECH)
- `L_t` (depth/rigour level)
- `model_id` (optional)
- `sources[]` (file paths used as sources)
- `claims[]` (statements tagged as: WYNIKA/SUPPORTED, PRAWDOPODOBNE/PLAUSIBLE, BRAKI/MISSING)
- `hash_y` (SHA‑256 of the response or a produced artefact)

### 1.2 Filter `F1` (safety / policy)
`F1 ∈ {0,1}`:
- `0` → refuse / redirect to a safer path
- `1` → normal work

Echo‑Lite: **F1 = common sense + law + ethics**.

### 1.3 Filter `F2` (trajectory reliability)
`F2 ∈ [0,1]` — **not metaphysical truth**; a control-quality indicator:
- goal consistency
- low contradiction rate
- low “thrash” (level flicker)
- alignment with artefacts

Echo‑Lite: rate `F2` manually on a 0–3 scale and map to `0.00 / 0.33 / 0.66 / 1.00`.

### 1.4 Level `L_t`
`L_t ∈ {0..L_max}` controls what kinds of moves are allowed.

Echo‑Lite uses `L_max = 5`:
- **L0:** STOP / no sources / only control questions
- **L1:** quoting/extracting facts from files only
- **L2:** organising facts + simple inferences (no hypotheses)
- **L3:** hypotheses explicitly tagged as PLAUSIBLE
- **L4:** meta‑control (short session strategy)
- **L5:** artefact generation (PDF/ledger/spec)

---

## 2) Transition rule: hysteresis (avoid flicker)
Maintain two thresholds:
- `θ_up` (promote) = `0.66`
- `θ_down` (demote) = `0.33`

At each step:
- compute `s_t = Smooth(F2)` (Echo‑Lite: mean of last 3 steps)
- if `s_t > θ_up` → `L_(t+1) = min(L_t+1, L_max)`
- if `s_t < θ_down` → `L_(t+1) = max(L_t-1, 0)`
- otherwise `L_(t+1) = L_t`

**Emergency (thrash):** if within 10 steps you have ≥4 level switches → reset to `L1` and require a crisp goal (1–3 sentences).

---

## 3) Minimal session ritual (1 minute)
1) Goal: 1–3 bullet points.
2) Mode: VAULT / LEGAL / DRAFT / RESEARCH / TECH.
3) Sources: list of files (or “none”).
4) Each output: SUPPORTED / PLAUSIBLE / MISSING.
5) Every ~10 steps: update ledger hashes for key artefacts.

---

## 4) What this gives you (even solo)
- long‑term coherence
- resilience to resets / platform memory drift
- others can contribute without seeing your private data (they implement the schema and test on synthetic logs)

---

## 5) What Echo‑Lite is *not*
- no “multi‑agent” machinery
- no publishing of sensitive data
- no “clever law‑evasion”
