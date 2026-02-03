# Start tutaj (Echo‑Lite)

Wybierz jedną z trzech ścieżek:

## Ścieżka A — chcę tylko bezpieczne publiczne repo (bez narzędzi)
1) Publikujesz `public_kit/PUBLIC_PACK/` jako repo na GitHubie.
2) Oryginały trzymasz w prywatnym vault (poza gitem).
3) Przed każdym releasem aktualizujesz `LEDGER__sha256.txt` i `FINGERPRINT.txt`.

## Ścieżka B — chcę minimalne narzędzia (zalecane)
1) To repo jest publiczne (kod + spec).
2) Prywatny vault trzymasz osobno.
3) Używasz `tools/tools/echo_ledger.py` do generowania/weryfikacji ledgerów.
4) Używasz `tools/tools/redact.py` + `tools/tools/echo_stack.py` do publikacji wycinków.

## Ścieżka C — jestem audytorem/recenzentem
1) Sprawdzasz, że `public_kit/PUBLIC_PACK/FINGERPRINT.txt` zgadza się z ledgerem.
2) Weryfikujesz SHA‑256 każdego pliku z ledgera.
3) Traktujesz tezy jako **tezy**, dopóki nie ma dowodów pierwotnych.

Dalej:
- Protokół publiczny: `public_kit/PUBLIC_PACK/ECHO_LITE__PUBLIC_PROTOCOL__BILINGUAL.md`
- Jak publikować bezpiecznie: `tools/docs/PUBLISHING_GUIDE.md`
- Spec: `tools/spec/ECHO_LITE_SPEC__v0.1__2026-01-29.md`
