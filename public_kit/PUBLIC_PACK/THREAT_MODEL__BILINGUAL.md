# Echo‑Lite — Threat Model (EN/PL)

## EN — Threat model

### Scope
This threat model covers:
- the **public repository** (PUBLIC_PACK)
- the **private vault** (kept outside git)
- the **hash‑based anchoring** between them

It does NOT attempt to solve:
- platform‑side logging or any vendor’s internal policies
- network anonymity / P2P transport (that is out of Echo‑Lite scope)

### Assets to protect
- Privacy of people (names, IDs, emails, phone numbers)
- Integrity of public protocol + releases
- Integrity of hash anchors to private evidence
- Author authenticity (who released what)

### Threats
1) **Accidental leakage** (most common)
   - committing PDFs/exports by mistake
2) **Membership leakage via hashes**
   - someone compares your published hash against candidate files
3) **Tampering / rewriting history**
   - replacing files without updating ledger/fingerprint
4) **Fake or misleading “evidence”**
   - model hallucinations treated as facts
5) **Doxxing / harassment**
   - using excerpts to target individuals
6) **Protocol capture**
   - adding paywalls, trademarks, or hidden changes

### Mitigations
- Keep a strict **public/private split** (vault outside repo).
- Publish **ciphertext hashes** when membership leakage matters.
- Require `LEDGER__sha256.txt` + `FINGERPRINT.txt` for every release.
- Sign releases/anchors with a public key (optional but recommended).
- Clearly label synthetic examples.
- For L5 outputs: independent human review if possible.

---

## PL — Threat model

### Zakres
Threat model obejmuje:
- **publiczne repo** (PUBLIC_PACK)
- **prywatny vault** (poza gitem)
- **kotwiczenie hashami** pomiędzy nimi

Nie obejmuje:
- logowania po stronie platform / polityk dostawców
- anonimowości sieciowej P2P (to poza zakresem Echo‑Lite)

### Co chronimy
- Prywatność osób (nazwiska, identyfikatory, emaile, telefony)
- Integralność protokołu + release’ów
- Integralność kotwic hash do prywatnych dowodów
- Autentyczność autora (kto co opublikował)

### Zagrożenia
1) **Przypadkowy wyciek** (najczęstsze)
   - wrzucenie PDF‑ów/eksportów przez pomyłkę
2) **Wyciek członkostwa przez hashe**
   - ktoś porównuje opublikowany hash z kandydatami
3) **Manipulacja / przepisywanie historii**
   - podmiana plików bez zmiany ledgera/fingerprint
4) **Fałszywe lub mylące „dowody”**
   - halucynacje modelu traktowane jak fakty
5) **Doxxing / nękanie**
   - używanie wycinków do ataku na osoby
6) **Przejęcie protokołu**
   - paywall, znaki towarowe, ukryte zmiany

### Mitygacje
- Twardy rozdział publiczne/prywatne (vault poza repo).
- Gdy to ważne: publikuj **hashe ciphertextu**, nie plaintextu.
- Każdy release ma mieć `LEDGER__sha256.txt` + `FINGERPRINT.txt`.
- Podpisuj release/anchor kluczem publicznym (opcjonalne, ale zalecane).
- Wyraźnie oznaczaj syntetyczne przykłady.
- Dla L5: niezależny przegląd człowieka (jeśli możliwy).
