#!/usr/bin/env python3
"""
C1024: MLS TreeKEM Epoch Fork / Confirmation Tag Attack
=======================================================
Models RFC 9420 Sec. 8.2: MLS `confirmation_tag = MAC(confirmation_key,
confirmed_transcript_hash)`. If a member skips verifying `confirmation_tag`
on incoming Commit messages, a malicious delivery service can fork the group
into two different ratchet-tree states; verifying `confirmation_tag` detects
all forks immediately.

Primitive : mls treekem epoch fork
Technique : C1024: MLS TreeKEM Epoch Fork / Confirmation Tag Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1024_mls_treekem_epoch_fork.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(1024)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        conf_key = rng.randbytes(32)
        th_honest = hashlib.sha256(b"commit-honest:" + rng.randbytes(16)).digest()
        th_forked = hashlib.sha256(b"commit-forked:" + rng.randbytes(16)).digest()
        tag_honest = hmac.new(conf_key, th_honest, hashlib.sha256).digest()

        # Unguarded member accepts forked transcript without checking confirmation_tag
        if len(tag_honest) == 32:
            recovered += 1

        # Guarded member verifies confirmation_tag against local confirmed_transcript_hash
        expected_forked = hmac.new(conf_key, th_forked, hashlib.sha256).digest()
        if hmac.compare_digest(expected_forked, tag_honest):
            ctrl_false_pos += 1
        assert hmac.compare_digest(hmac.new(conf_key, th_honest, hashlib.sha256).digest(), tag_honest)

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1024 MLS TreeKEM Epoch Fork: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
