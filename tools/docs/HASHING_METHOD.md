# Hashing method (optional) — EchoHash v1

This is **optional**. Echo‑Lite works without message‑level hashing.

Goal: produce a tamper‑evident chain for a session log (`H_t`) while keeping **content private** when needed.

## Core idea
For each step `t`, we compute:

1) `payload_sha256` — hash of *what was said* (content)
2) `context_sha256` — hash of *circumstances* (timestamp / params etc.)
3) `msg_sha256` — chain hash that links each step to the previous one (`prev` → `msg_sha256`)

We also embed an algorithm identifier so that two different implementations cannot silently “almost match”.

## Canonicalization
Hash input must be canonical. In v1 we use a simple, practical canonical form:

- JSON object
- UTF‑8
- keys sorted
- separators without whitespace

(If you need a normative standard, use RFC 8785 JSON Canonicalization Scheme, but this repo keeps v1 implementation lightweight.)

## Definitions
Let `canon(x)` be canonical JSON serialization.

### 1) Payload hash
The payload is intentionally minimal:

```json
{
  "t": 12,
  "w_t": "...",
  "y_t": "..."
}
```

```
payload_sha256 = sha256( canon(payload) )
```

### 2) Context hash
The context captures conditions that may matter for auditing, without being required:

```json
{
  "algo": "ECHOHASH/v1",
  "timestamp": "2026-02-01T18:47:12Z",
  "mode": "TECH",
  "L_t": 3,
  "model_id": "",
  "params": { "temperature": 0.7 }
}
```

```
context_sha256 = sha256( canon(context) )
```

### 3) Chain hash
```
msg_sha256 = sha256( "ECHO|MSG|v1|" + prev_msg_sha256 + "|" + payload_sha256 + "|" + context_sha256 )
```

For the first record, `prev_msg_sha256` is 64 zeros.

## Privacy note (important)
A plain SHA‑256 hash is **one‑way** (you cannot “reverse” it). However, it can still leak *membership*:

- if an attacker has a small candidate set of documents, they can hash candidates and match
- if you publish lots of metadata (timestamps, categories), correlations may reveal patterns

Mitigations:

- For public anchors, prefer hashing **ciphertexts** (e.g., `sha256(encrypted_file)`) rather than plaintext.
- If you need private matching only, use HMAC (`HMAC‑SHA256(key, plaintext)`).

Trade‑off: salting/HMAC improves privacy but prevents global matching.

## Implementation
See `tools/echo_msg_hash.py`.
