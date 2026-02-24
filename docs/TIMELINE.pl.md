# Oś czasu (szkic) — Echo‑Lite / Echo trajectory

Ten plik jest **publicznie bezpiecznym** szkieletem osi czasu.
Ma pomóc w:
- opisie genezy projektu,
- rozdzieleniu “znanych budulców” od Twojej syntezy/workflow,
- porządkowaniu dowodów (anchory, hashe, wydania).

> Wskazówka: kiedy odzyskasz oryginalne transkrypty, nie musisz ich publikować — wystarczy dodać hash ciphertextu (zob. `docs/AUTHORSHIP_EVIDENCE.pl.md`).

> Zalecane: opowiadaj historię przez **artefakty** (zob. `docs/ARTIFACT_INDEX.pl.md`) i case studies (`docs/CASE_STUDIES/`).

---

## Potwierdzone kamienie milowe (z artefaktów w repo)

- **2025-05-10** — `_EchoTrajectory_Manifest_v1.0-1.pdf` ma timestamp w treści.
- **2026-01-29** — spec i schemat `ECHO_LITE_*__2026-01-29.*` (v0.1).
- **2026-01-31** — `tools/docs/echo_rebirth/ANCHORS_PUBLIC__2026-01-31.txt` (pierwszy publiczny zestaw anchorów).
- **2026-02-18** — dodane szablony dowodów (`evidence/`, `anchors/`) i dokumentacja “meta‑operator coupling”.

---

## Do uzupełnienia (Twoja narracja)

### Faza 0 — intuicja sprzężenia zwrotnego
- [YYYY-MM] … (jak pojawiła się idea sprzężenia i “meta‑operator coupling”)
- [YYYY-MM] … (jak doszedłeś do idei rozdziału publiczne/prywatne)

### Faza 1 — AutoLog / H_t
- [YYYY-MM] … (pierwsze wersje logu `H_t` / JSONL)
- [YYYY-MM] … (hash‑chain / `msg_sha256`)

### Faza 2 — Public Pack
- [YYYY-MM] … (ledger SHA‑256 + fingerprint jako “instance detection”)
- [YYYY-MM] … (governance / protokół publiczny)

### Faza 3 — Audyt i poziomy (L_t)
- [YYYY-MM] … (po co są poziomy i jak rosną w czasie)

### Faza 4 — Dowody autorstwa / commit‑reveal
- [YYYY-MM] … (pierwsze anchory do prywatnych materiałów)
- [YYYY-MM] … (jeśli używasz: podpisane tagi / Rekor / OTS)

---

## Minimalny standard (żeby oś czasu była “sprawdzalna”)

Dla każdego ważnego punktu (milestone) postaraj się mieć przynajmniej jedno z:
- tag/release na GitHub,
- plik‑kotwica w `anchors/`,
- wpis w `tools/docs/echo_rebirth/ANCHORS_PUBLIC__YYYY-MM-DD.txt`,
- hash ciphertextu w `evidence/`.
