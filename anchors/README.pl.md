# Anchory (publiczne zobowiązania)

Ten folder trzyma małe, publicznie bezpieczne pliki‑„kotwice”, które wiążą:

- **fingerprint publicznego wydania** (z `public_kit/PUBLIC_PACK/FINGERPRINT.txt`), oraz
- hashe **zaszyfrowanych artefaktów prywatnych** (ciphertextów), trzymanych w `evidence/`.

Główny plik to:

- `ANCHOR_PUBLIC.json`

Typowy workflow:
1) Tworzysz zaszyfrowany bundle prywatnych materiałów (`age`/`gpg`/`7z`).
2) Liczysz SHA‑256 ciphertextu i zapisujesz w `evidence/*.sha256`.
3) Uzupełniasz `ANCHOR_PUBLIC.json` (`ciphertext_hashes`).
4) Commit + (opcjonalnie) podpisany tag.

Zobacz: `docs/AUTHORSHIP_EVIDENCE.pl.md`.
