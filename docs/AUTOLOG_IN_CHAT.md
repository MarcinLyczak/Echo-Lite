# No-terminal mode: AutoLog in chat

Echo‑Lite can be used with **zero terminal commands**.

The idea: during the conversation, the assistant emits a **machine-readable append line** for each step. You (or any user) can later copy these lines into a file `Ht.jsonl` (JSONL).

This mode is meant for people who do not want to run commands or manage files during the session.

## How it works

- After each assistant message, append exactly **one** line that starts with:

  `HT_APPEND `

  followed by a **minified JSON object**.

- The JSON object should be an `H_t` record (or a minimal subset) and must:
  - never guess facts
  - if a field is unknown, use `"UNKNOWN"` or omit the field
  - avoid duplicating sensitive content (prefer hashes / redacted previews)

- When the user says `EXPORT_HT`, output the concatenation of all `HT_APPEND` objects so far as pure JSONL (no commentary).

## Recommended minimal record

Use this minimal schema for AutoLog:

```json
{
  "t": 12,
  "timestamp": "2026-02-01T18:47:12Z",
  "mode": "TECH",
  "L_t": 3,
  "algo": "ECHOHASH/v1",
  "prev": "000000...",
  "payload_sha256": "...",
  "context_sha256": "...",
  "msg_sha256": "...",
  "notes": "optional"
}
```

- `payload_sha256`, `context_sha256`, `msg_sha256` follow `docs/HASHING_METHOD.md`.
- `prev` is accepted as a short alias for `prev_msg_sha256`.
- If you do not want hashing, you may omit these fields.

## Optional: PAIR mode (log user + assistant)

If you want a **symmetric** and more auditable transcript, you can log **two records per turn**:

- one record for the *user message* (`role: "user"`)
- one record for the *assistant message* (`role: "assistant"`)

Recommended conventions (to stay compatible with the existing `H_t` tooling):

- Keep `t` **unique per record** (so a PAIR turn consumes two `t` values).
- Use `turn` (int) or `turn_id` (string) to group the pair.
- In a minimal privacy-first setup you can omit `w_t` / `y_t` and rely on hashes + short redacted `notes`.

Example:

```text
HT_APPEND {"t":12,"turn":6,"role":"user","timestamp":"2026-02-01T18:47:12Z","mode":"TECH","L_t":3,"algo":"ECHOHASH/v1","prev":"...","payload_sha256":"...","context_sha256":"...","msg_sha256":"...","notes":"user msg (redacted)"}
HT_APPEND {"t":13,"turn":6,"role":"assistant","timestamp":"2026-02-01T18:47:20Z","mode":"TECH","L_t":3,"algo":"ECHOHASH/v1","prev":"...","payload_sha256":"...","context_sha256":"...","msg_sha256":"...","notes":"assistant reply"}
```

## Copy‑paste starter prompt

Paste this at the beginning of a chat:

> **AUTOLOG MODE (Echo‑Lite)**
> 
> After every assistant response, append exactly one line starting with `HT_APPEND ` followed by a single minified JSON object.
> - Do **not** guess missing facts.
> - If a field is unknown, write `"UNKNOWN"` or omit it.
> - Do not repeat private content; prefer hashes and short redacted previews.
> 
> When I say `EXPORT_HT`, output only the JSONL (each `HT_APPEND` object on its own line) and nothing else.


## Levels (audit progress)

`L_t` is required. Recommended: treat it as a user-facing **audit level** (progress number). See: tools/docs/AUDIT_LEVELS.md.

Also see (background): SLSA levels, RFC 6962, Sigstore Rekor, NIST SP 800‑92.

## Optional: validate later

If you or an advanced user later wants to validate an exported `Ht.jsonl`:

```bash
python3 tools/tools/echo_ht_validate.py Ht.jsonl --lmax 5 --profile autolog
python3 tools/tools/echo_ht_report.py    Ht.jsonl --lmax 5

# extra helpers
python3 tools/tools/echo_levels.py Ht.jsonl --lmax 5
python3 tools/tools/echo_levels.py --ref
python3 tools/tools/echo_recall.py Ht.jsonl --last 20
```

This validation is optional and not required for the “no-terminal” workflow.

If you want a JSON Schema that matches the minimal AutoLog profile, see:
tools/spec/ECHO_LITE_Ht_SCHEMA__autolog_min__v0.1__2026-02-18.json.
