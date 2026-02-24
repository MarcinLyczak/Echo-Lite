# ECHO-SYNC (v0.1.4 add-on)

To narzędzie łączy w jednym miejscu:
- weryfikację ledgera WORK (LOCAL_STATE_LEDGER__WORK__*.txt)
- weryfikację ledgera CANON (30_LEDGER/LEDGER__sha256.txt)
- wyliczenie PACK_FINGERPRINT = sha256(LEDGER__sha256.txt)
- utworzenie nowego, niezmiennego snapshotu CANON (zamiast dopisywać do starego)

## Dlaczego
W praktyce najczęstszy błąd to:
- grepowanie tylko stdout, gdy błędy lecą na stderr (przy sha256sum -c)
- mutowanie starego CANON i potem „fingerprint differs”.

`tools/echo_sync.py` robi weryfikację w Pythonie (bez stderr pułapki) i ma komendę snapshot.

## Szybkie użycie

### Verify
```bash
python3 tools/tools/echo_sync.py verify \
  --work-ledger ~/ECHO_CLEANROOM/STATE/LOCAL_STATE_LEDGER__WORK__YYYYMMDD_HHMMSS_after_drops.txt \
  --work-root   ~/ECHO_CLEANROOM/WORK \
  --canon-dir   ~/ECHO_CLEANROOM/CANON/ECHO_CHANNEL__CANON__YYYYMMDD_HHMMSS \
  --evidence-ledger ~/Downloads/ECHO_EVIDENCE_LEDGER__sha256__YYYY-MM-DD.txt \
  --quiet-ok
```

### Snapshot
```bash
python3 tools/tools/echo_sync.py snapshot \
  --canon-dir ~/ECHO_CLEANROOM/CANON/ECHO_CHANNEL__CANON__YYYYMMDD_HHMMSS \
  --out-dir   ~/ECHO_CLEANROOM/CANON/ECHO_CHANNEL__CANON__SNAPSHOT__$(date -u +%F_%H%M%S) \
  --drop ~/ECHO_CLEANROOM/STATE/LOCAL_STATE_LEDGER__WORK__YYYYMMDD_HHMMSS_after_drops.txt \
  --drop ~/Downloads/ECHO_EVIDENCE_LEDGER__sha256__YYYY-MM-DD.txt
```
