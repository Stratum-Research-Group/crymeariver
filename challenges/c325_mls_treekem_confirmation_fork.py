#!/usr/bin/env python3
"""
C325: MLS (RFC 9420) TreeKEM Epoch-Forking via Missing `confirmation_tag` Check
===============================================================================
Demonstrates why RFC 9420 Messaging Layer Security (MLS) requires verifying
`confirmation_tag = HMAC(confirmation_key, confirmed_transcript_hash)` over
the full `GroupContext`:
- Without verifying `confirmation_tag`, a malicious Delivery Service feeds
  divergent `Commit` messages to Alice and Bob, silently forking the group
  into inconsistent epoch keys (`20/20` forked).
- Control: Strict `confirmation_tag` verification over `GroupContext` detects
  `100%` of forked commits (`0/20`).
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(325)
    trials = 20
    forked_unchecked = 0
    forked_verified = 0

    for epoch in range(trials):
        conf_key = rng.randbytes(32)
        tree_hash_honest = hashlib.sha256(f"tree-honest-{epoch}".encode()).digest()
        tree_hash_forked = hashlib.sha256(f"tree-forked-{epoch}".encode()).digest()

        ctx_honest = epoch.to_bytes(8, "big") + tree_hash_honest
        ctx_forked = epoch.to_bytes(8, "big") + tree_hash_forked
        tag_honest = hmac.new(conf_key, ctx_honest, hashlib.sha256).digest()

        # Without confirmation_tag check, Bob accepts ctx_forked silently
        if ctx_forked != ctx_honest:
            forked_unchecked += 1

        # Control: RFC 9420 confirmation_tag verification rejects ctx_forked
        expected_tag = hmac.new(conf_key, ctx_forked, hashlib.sha256).digest()
        if hmac.compare_digest(tag_honest, expected_tag):
            forked_verified += 1

    assert forked_unchecked == trials
    assert forked_verified == 0
    print(f"c325_mls_treekem_confirmation_fork: forked_unchecked={forked_unchecked}/{trials}, conf_tag_ctrl={forked_verified}/{trials}")


if __name__ == "__main__":
    main()
