#!/usr/bin/env python3
"""EchoComm: minimal commit-reveal voting helper.

This is transport-agnostic: it produces/consumes JSON "envelopes".
You can send them via email/Matrix/Signal/USB — doesn't matter.

Subcommands:
  commit: compute commitment hash + JSON envelope
  reveal: verify commitment and output reveal envelope

Example:
  python3 tools/tools/echo_vote.py commit --thread ECHO-DEC-0007 --vote YES --from ABCDEF...
  python3 tools/tools/echo_vote.py reveal --thread ECHO-DEC-0007 --vote YES --nonce <nonce> --commit <hash> --from ABCDEF...
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def make_commit(thread: str, vote: str, nonce: str) -> str:
    payload = f"{thread}|{vote}|{nonce}".encode('utf-8')
    return sha256_hex(payload)


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)

    ap_c = sub.add_parser('commit', help='create commit envelope')
    ap_c.add_argument('--thread', required=True)
    ap_c.add_argument('--vote', required=True, choices=['YES', 'NO', 'ABSTAIN'])
    ap_c.add_argument('--nonce', default=None, help='if omitted, random 16 bytes hex')
    ap_c.add_argument('--from', dest='from_fp', required=True, help='fingerprint / identifier')

    ap_r = sub.add_parser('reveal', help='create reveal envelope and verify commit')
    ap_r.add_argument('--thread', required=True)
    ap_r.add_argument('--vote', required=True, choices=['YES', 'NO', 'ABSTAIN'])
    ap_r.add_argument('--nonce', required=True)
    ap_r.add_argument('--commit', required=True)
    ap_r.add_argument('--from', dest='from_fp', required=True)

    args = ap.parse_args()

    if args.cmd == 'commit':
        nonce = args.nonce or os.urandom(16).hex()
        c = make_commit(args.thread, args.vote, nonce)
        env: Dict[str, Any] = {
            'type': 'vote_commit',
            'thread': args.thread,
            'ts': utc_now_iso(),
            'from': args.from_fp,
            'commit': c,
            # do NOT include vote/nonce in commit envelope
        }
        print(json.dumps({'envelope': env, 'nonce_keep_secret': nonce}, ensure_ascii=False, indent=2))
        return 0

    if args.cmd == 'reveal':
        c = make_commit(args.thread, args.vote, args.nonce)
        ok = (c.lower() == args.commit.lower())
        env = {
            'type': 'vote_reveal',
            'thread': args.thread,
            'ts': utc_now_iso(),
            'from': args.from_fp,
            'vote': args.vote,
            'nonce': args.nonce,
            'commit': args.commit,
            'commit_verified': bool(ok),
        }
        print(json.dumps({'envelope': env}, ensure_ascii=False, indent=2))
        return 0 if ok else 2

    return 2


if __name__ == '__main__':
    raise SystemExit(main())
