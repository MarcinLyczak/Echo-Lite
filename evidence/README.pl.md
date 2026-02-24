# Evidence (publicznie bezpieczne zobowiązania)

Ten folder służy do trzymania **publicznie bezpiecznych zobowiązań** do materiału prywatnego:
- sumy kontrolne (`*.sha256`),
- zaszyfrowane artefakty (`*.age`, `*.gpg`, `*.7z`),
- krótkie manifesty.

Nie commituj oryginałów w plaintext ani kluczy / haseł do odszyfrowania.

## Jak to spiąć z resztą repo (zalecane)

1) Wrzuć tu `*.sha256` (i ewentualnie ciphertext).
2) Uzupełnij `anchors/ANCHOR_PUBLIC.json` (fingerprint packa + hashe ciphertextu).
3) (opcjonalnie) dopisz to samo do `tools/docs/echo_rebirth/ANCHORS_PUBLIC__YYYY-MM-DD.txt`.

Zobacz: `docs/AUTHORSHIP_EVIDENCE.pl.md`.


## Prywatne metadane (nie publikuj)

Repo może trzymać prywatną kopię metadanych w `evidence/_private/` (np. oryginalne nazwy plików, liczniki, zakresy dat).
Nie publikuj tego folderu. Publicznie publikuj tylko hashe ciphertextów oraz publicznie bezpieczne `*.meta.json`.
