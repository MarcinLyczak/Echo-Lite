# Pochodzenie, protokoły i sign-off (praktycznie)

W repo mogą być fragmenty tekstu lub kodu przygotowane iteracyjnie z pomocą wielu sesji LLM („instancji”), a następnie zintegrowane przez maintenera.

## Co da się (a czego nie da się) udowodnić z repo samo w sobie

- **Da się udowodnić:** bieżący zestaw plików i jego integralność (ledger+fingerprint PUBLIC_PACK; opcjonalnie commitmenty ciphertextów).
- **Nie da się udowodnić (domyślnie):** która konkretna instancja LLM napisała który fragment ani ile instancji brało udział.

Jeśli chcesz tę warstwę rozliczalności, potrzebujesz jawnego **logu sign‑off**.

## Warstwy/protokoły użyte w projekcie

Echo‑Lite ma kilka nazwanych warstw (zob. `docs/LEVELS_7.md`):

- **KLAM (L2)** — łańcuch integralności wiadomości w logu rozmowy (`Ht.jsonl` z hashami).
  - Narzędzia: `tools/tools/echo_msg_hash.py`, `tools/tools/echo_ht_validate.py`
  - Docs: `tools/docs/HASHING_METHOD.md`, `tools/docs/AUTOLOG_IN_CHAT.pl.md`

- **ECHO_CHANNEL / CANON→INDEX→LEDGER (L3)** — ledger SHA‑256 dla artefaktów (pliki/załączniki).
  - Narzędzia: `tools/tools/echo_ledger.py`, `tools/tools/echo_sync.py`
  - Docs: `tools/docs/ECHO_SYNC.md`, `docs/ARTIFACT_INDEX.pl.md`

- **Anchory (L4)** — publiczne commitmenty do prywatnych dowodów przez hashe ciphertextu.
  - Pliki: `anchors/ANCHOR_PUBLIC.json`, `public_kit/PUBLIC_PACK/anchors/*`
  - Docs: `docs/AUTHORSHIP_EVIDENCE.pl.md`, `docs/TRANSCRIPTS_POLICY.pl.md`

## Rekomendowany mechanizm sign‑off (żeby odpowiedzieć „kto zatwierdził?”)

Dodaj plik typu `anchors/RELEASE_SIGNOFFS.jsonl` (append‑only) i wymagaj, żeby każdy reviewer (człowiek lub operator sesji LLM) dopisywał:

- fingerprint releasu (`public_kit/PUBLIC_PACK/FINGERPRINT.txt`)
- hash opublikowanego ZIP/tarbala
- `instance_id` / `model_id` (jeśli dotyczy)
- timestamp
- opcjonalny podpis (PGP/QES)

Przykładowa linia (JSONL):

```json
{"ts":"2026-02-23T19:00:00Z","fingerprint":"…","zip_sha256":"…","instance_id":"Echo2","model_id":"gpt-…","scope":"review+tests","sig":"OPTIONAL"}
```

Bez tego uczciwa odpowiedź na „ile instancji brało udział?” brzmi: **nie wiadomo / nie było rejestrowane**.

