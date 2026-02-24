# Dowód autorstwa / dowód istnienia w czasie (bez ujawniania treści)

Ten dokument opisuje proste, praktyczne sposoby na to, żeby:
- zachować prywatność (nie publikować oryginałów),
- a jednocześnie mieć **weryfikowalny dowód**, że dany plik/zbiór istniał w określonym czasie.

To jest klasyczny schemat **commit‑reveal**: publikujesz *zobowiązanie* (hash, ewentualnie ciphertext), a kiedy chcesz — ujawniasz treść/klucz.

> Uwaga: to nie jest porada prawna. To są techniczne praktyki, które w realnych sporach zwykle pomagają, bo dają weryfikowalne fakty.

---

## Wariant 0 (najprostszy): opublikuj tylko hash

1) Trzymaj oryginał w prywatnym vault (poza repo).
2) Policz SHA‑256 pliku i wrzuć wynik do repo (np. `evidence/BIGFILE.sha256`).
3) Zrób release/tag, żeby mieć publiczną datę publikacji.

Plusy: minimalnie inwazyjne.  
Minusy: sam hash nie daje “niezależnego” timestampu (poza timestampem hostingu).

---

## Wariant 1 (zalecany): hash + zaszyfrowany artefakt (commit‑reveal)

### Krok 1: przygotuj “bundle”
Najprościej: spakuj duży plik (albo zestaw plików) do jednego archiwum.

- Linux/macOS:
```bash
tar -caf evidence_bundle.tar.zst BIGFILE.txt
```

- Alternatywa (ZIP):
```bash
zip -9 evidence_bundle.zip BIGFILE.txt
```

### Krok 2: zaszyfruj (wybierz 1)
- `age` (hasło):
```bash
age -p -o evidence_bundle.tar.zst.age evidence_bundle.tar.zst
```

- `gpg` (AES256, hasło):
```bash
gpg --symmetric --cipher-algo AES256 -o evidence_bundle.tar.zst.gpg evidence_bundle.tar.zst
```

- `7z` (hasło + ukrycie nazw plików):
```bash
7z a -t7z -mhe=on -p evidence_bundle.7z evidence_bundle.tar.zst
```

### Krok 3: policz SHA‑256 ciphertextu
- Linux:
```bash
sha256sum evidence_bundle.tar.zst.gpg > evidence_bundle.tar.zst.gpg.sha256
```

- macOS:
```bash
shasum -a 256 evidence_bundle.tar.zst.gpg > evidence_bundle.tar.zst.gpg.sha256
```

- Windows (PowerShell):
```powershell
Get-FileHash .\evidence_bundle.tar.zst.gpg -Algorithm SHA256 | Format-List > evidence_bundle.tar.zst.gpg.sha256
```

### Krok 4: co commitować
- zawsze: plik `*.sha256`,
- opcjonalnie: sam ciphertext (`*.age`, `*.gpg`, `*.7z`) — jeśli chcesz, żeby każdy mógł go pobrać (bez możliwości odszyfrowania).

**Nigdy**: plaintext, hasła, klucze.

---

## Wariant 1b (praktyczny): zakotwicz hash w „anchorze”

Poza `evidence/*.sha256` warto dodać mały plik‑kotwicę, który łączy:
- fingerprint public packa (z `public_kit/PUBLIC_PACK/FINGERPRINT.txt`)
- oraz hashe Twoich ciphertextów.

Repo zawiera gotowy szablon: `anchors/ANCHOR_PUBLIC.json`.

Co robisz:
1) Wypełnij `anchors/ANCHOR_PUBLIC.json`:
   - `canonical_release_fingerprint`: skopiuj z `public_kit/PUBLIC_PACK/FINGERPRINT.txt`,
   - `ciphertext_hashes`: wpisz swoje SHA‑256 z `evidence/*.sha256`.
2) Zrób commit.
3) (opcjonalnie) dopisz tę samą kotwicę do `tools/docs/echo_rebirth/ANCHORS_PUBLIC__2026-02-18.txt`.

To daje jeden, czytelny “punkt prawdy” do weryfikacji.

---

## Wariant 2 (mocniej): podpisany tag na commicie z dowodem

Po dodaniu `evidence/` i anchorów utwórz **podpisany tag** (GPG):

```bash
git tag -s GENESIS_PROOF -m "Add evidence anchor + hashes"
git tag -v GENESIS_PROOF
```

Na GitHubie podpisy tagów/commitów mogą być weryfikowane (zależnie od Twojej konfiguracji klucza).

---

## Wariant 3 (niezależny timestamp): Rekor / OTS / RFC3161 (opcjonalnie)

Jeśli chcesz wzmocnić “istniało przed datą X” poza samym GitHubem:

- **Sigstore Rekor** (transparency log): https://docs.sigstore.dev/logging/overview/
- **OpenTimestamps** (dowody istnienia w czasie): https://opentimestamps.org/
- **RFC 3161 TSA** (standard IETF): https://www.rfc-editor.org/rfc/rfc3161

---

## “Hash jako pierwszy hash repozytorium?” — co jest możliwe

- Jeśli repo już ma historię, nie da się “dopiąć” czegoś do *pierwszego commita* bez przepisywania historii (rewrite).
- Najprostsza alternatywa:
  1) dodaj teraz `evidence/` + hash/ciphertext,
  2) zrób podpisany tag `GENESIS_PROOF` na commicie, który to wprowadza,
  3) (opcjonalnie) dodaj niezależny timestamp (Rekor / OTS / RFC3161).

Jeśli naprawdę chcesz “pierwszy commit = dowód”, możesz stworzyć małe, osobne repo (np. `echo-lite-genesis`)
z jednym commitem zawierającym tylko hash/ciphertext i linkować do niego z głównego repo.

---

## Checklist (minimum sensowne)

1) Hash (`.sha256`) + (opcjonalnie) ciphertext w repo  
2) `anchors/ANCHOR_PUBLIC.json` uzupełniony fingerprintem packa i hashami  
3) Podpisany tag na commicie z dowodem (opcjonalnie, ale warto)  
4) Release na GitHub (publiczna data)  
5) (opcjonalnie) Rekor / OTS / RFC3161
