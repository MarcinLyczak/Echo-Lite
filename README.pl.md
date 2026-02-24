# Echo‑Lite (Public Kit + Tools)

## Co to jest (1 akapit)

Echo‑Lite to operacyjny, publicznie bezpieczny workflow do pracy człowiek–AI wtedy, gdy kontekst potrafi się rwać (reset sesji, rozproszone wątki, zmiana narzędzi). Zamiast polegać na “pamięci”, kotwiczy współpracę w artefaktach: publicznej, samoweryfikującej paczce (protokół/specyfikacja + ledger SHA‑256 + fingerprint) oraz opcjonalnym powiązaniu z prywatnymi dowodami przez hashe ciphertextu.

## Czym to jest (i czym nie jest)

Echo‑Lite to protokół + narzędzia do **uczciwej, audytowalnej, zdecentralizowanej współpracy człowiek↔AI**, odpornej na “resety” historii, zmiany polityk i ciche podmiany logów na pojedynczej platformie.

**To nie jest narzędzie do przesłuchań.**  
Echo‑Lite nie jest projektowane do przymusu, inwigilacji, „wypytywania” ani wyciągania zeznań. Zakłada współpracę dobrowolną, transparentną i weryfikowalną.

Zobacz:
- `docs/LEVELS_7.md` — 7‑poziomowy model dojrzałości wdrożenia
- `docs/USE_POLICY.md` — polityka użycia (bez przymusu)
- `docs/DEPLOYMENT.md` — wymagania wdrożeniowe (testy, kopie, kotwice czasu)
- `docs/GOVERNANCE.md` — role i minimum governance (release, kotwice czasu, łącznik, fundacja)

## Wkład (co to repo daje)

W odróżnieniu od podejść, które kończą się na samym logowaniu, Echo‑Lite domyka brakującą warstwę operacyjną:
1) **Publiczna paczka samoweryfikująca**: `public_kit/PUBLIC_PACK/` + `LEDGER__sha256.txt` + `FINGERPRINT.txt`.
2) **Twardy podział publiczne/prywatne**: oryginały trzymasz w prywatnym vault; publikujesz tylko redakcję i/lub hashe ciphertextu (anchory).
3) **Restart po utracie kontekstu**: prosty handshake zaczynający się zawsze od plików kanonicznych + ledgera/fingerprint.

Repo dostarcza szablony i strukturę referencyjną, żeby bezpieczna publikacja i weryfikacja integralności były powtarzalne.

## Related work / kontekst

Echo‑Lite jest blisko idei nienaruszalnych rejestrów i transparency logs oraz propozycji “audit trails” dla LLM. My skupiamy się na warstwie operacyjnej: wersjonowaniu, redakcji i kotwiczeniu dowodów w realnej, zdecentralizowanej współpracy.

---


## Dokumentacja (od czego zacząć)


- Mapa artefaktów: `docs/ARTIFACT_INDEX.pl.md`
- Case studies: `docs/CASE_STUDIES/`
- Polityka transkryptów: `docs/TRANSCRIPTS_POLICY.pl.md` (surowe transkrypty prywatnie)
- Start: `docs/START_HERE.pl.md`
- Notatka projektowa (meta‑operator coupling): `docs/COUPLING_NOTES.pl.md`
- Dowód autorstwa / commit‑reveal: `docs/AUTHORSHIP_EVIDENCE.pl.md`
- Oś czasu (szkic): `docs/TIMELINE.pl.md`
- Atrybucje/licencje treści zewnętrznych: `THIRD_PARTY_NOTICES.pl.md`
- Podziękowania: `docs/ACKNOWLEDGEMENTS.pl.md`
- Pochodzenie + sign-off (kto zatwierdził co): `docs/PROVENANCE_AND_SIGNOFF.pl.md`
- Heritage (opcjonalne, możesz trzymać prywatnie): `tools/docs/heritage/README.md` (stylizowane artefakty historyczne; w razie potrzeby publikuj tylko hashe)


## Struktura repo

Repo jest celowo rozdzielone na:
- `public_kit/` — **public kit** (protokół, governance, ledger, fingerprint)
- `tools/` — opcjonalne minimalne narzędzia CLI (walidacja, hashe, ledger, redakcja, stack pack, głosowania)

> Publikuj tylko to, co bezpieczne. Oryginały (PDF/eksporty/ID) trzymaj **prywatnie**.

## Maintainer
- Marcin Łyczak (ORCID: 0000-0001-6795-1749)

## Szybki start (publikacja bezpieczna)
1) Zacznij od `public_kit/PUBLIC_PACK/`.
2) Trzymaj realne dowody w osobnym **prywatnym vault** (patrz `public_kit/PRIVATE_VAULT_TEMPLATE/`).
3) Przed każdym releasem/tagiem:
   - odśwież `public_kit/PUBLIC_PACK/LEDGER__sha256.txt`
   - odśwież `public_kit/PUBLIC_PACK/FINGERPRINT.txt`

**Definicja:** `FINGERPRINT.txt = sha256(LEDGER__sha256.txt)`.

## Wsparcie / donacje
- Opcje wsparcia (placeholdery): `public_kit/PUBLIC_PACK/SUPPORT__BILINGUAL.md`
- Szablon polityki transparentności: `public_kit/PUBLIC_PACK/governance/FUNDS_POLICY.template.md`

## Licencja
MIT.

English README: `README.md`

## Start tutaj
- `docs/START_HERE.pl.md` (PL)
- `docs/START_HERE.md` (EN)
- `docs/FAQ.md` (EN/PL)

## CI
Repo ma workflow GitHub Actions, który weryfikuje integralność PUBLIC_PACK na PR/push (`.github/workflows/ci.yml`).
