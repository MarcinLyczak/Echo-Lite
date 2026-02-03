# Echo‑Lite — PUBLIC_PACK (safe to publish)

This directory is designed to be **published as a standalone GitHub repo**.
It contains only **public‑safe** material:
- protocol/specs,
- governance templates,
- a SHA‑256 ledger + fingerprint.

**Never** put raw PDFs/exports/IDs here.

---

## EN — What this is

Echo‑Lite is a method for building a **tamper‑evident public record** while keeping sensitive evidence in a **private vault**.

### Verify (2 steps)
1) `FINGERPRINT.txt` must equal `sha256(LEDGER__sha256.txt)`.
2) Every file listed in `LEDGER__sha256.txt` must match its SHA‑256.

### Minimal workflow
1) Edit/extend the protocol templates in this folder.
2) Before each release/tag:
   - regenerate `LEDGER__sha256.txt` (excluding `FINGERPRINT.txt`),
   - regenerate `FINGERPRINT.txt`.
3) Tag a release and reference the fingerprint.

**Optional (recommended):** publish a signed statement that links a public fingerprint to ciphertext hashes of private evidence (see `anchors/ANCHOR_PUBLIC.template.json`).

### Who this is for
- people documenting disputes (legal/HR/platform),
- journalists/researchers maintaining provenance,
- open‑source projects that want a transparent “paper trail”.

**Non‑goal:** this does not provide legal advice or anonymity.

---

## PL — Co to jest

Echo‑Lite to metoda budowania **publicznego, nienaruszalnego w praktyce** zapisu pracy, przy trzymaniu wrażliwych dowodów w **prywatnym vault**.

### Weryfikacja (2 kroki)
1) `FINGERPRINT.txt` musi być równe `sha256(LEDGER__sha256.txt)`.
2) Każdy plik z `LEDGER__sha256.txt` musi zgadzać się z SHA‑256.

### Minimalny workflow
1) Edytujesz/dokładasz szablony protokołu w tym folderze.
2) Przed każdym releasem/tagiem:
   - odświeżasz `LEDGER__sha256.txt` (z wykluczeniem `FINGERPRINT.txt`),
   - odświeżasz `FINGERPRINT.txt`.
3) Robisz tag i w opisie releasu podajesz fingerprint.

**Opcjonalnie (zalecane):** publikujesz podpisane oświadczenie wiążące fingerprint z hashami ciphertextu prywatnych dowodów (zob. `anchors/ANCHOR_PUBLIC.template.json`).

### Dla kogo
- osoby dokumentujące spory (prawo/HR/platformy),
- dziennikarze/badacze (proweniencja),
- projekty open‑source, które chcą transparentnego śladu decyzji.

**To nie jest:** porada prawna ani narzędzie anonimizacji.
