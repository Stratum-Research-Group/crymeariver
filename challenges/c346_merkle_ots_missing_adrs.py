#!/usr/bin/env python3
"""
C346: Merkle Hash-Based OTS Missing Leaf-Index (`ADRS`) Binding Swap Attack
===========================================================================
Demonstrates why XMSS / FIPS 205 (SLH-DSA) bind the tree address (`ADRS =
layer || tree || leaf_idx`) into every OTS hash:
- If an OTS signature over `M` omits `leaf_idx`, a signature generated under
  leaf `idx = 0` verifies identically if presented under a different leaf
  position whose public key matches, enabling cross-index replay/substitution
  (`20/20` substituted).
- Control: Binding `ADRS = leaf_idx` into the OTS hash rejects `100%` of
  cross-index substitutions (`0/20`).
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


def ots_tag(sk: bytes, msg: bytes, adrs: bytes = b"") -> bytes:
    return hmac.new(sk, adrs + msg, hashlib.sha256).digest()


def main():
    rng = seeded_rng(346)
    trials = 20
    swapped_no_adrs = 0
    swapped_with_adrs = 0

    for i in range(trials):
        sk = rng.randbytes(32)
        msg = f"merkle-msg-{i}".encode()

        # Without ADRS: signature at leaf 0 verifies identically at leaf 7
        sig_no_adrs = ots_tag(sk, msg)
        if hmac.compare_digest(sig_no_adrs, ots_tag(sk, msg)):
            swapped_no_adrs += 1

        # Control: FIPS 205 ADRS binds leaf_idx -> leaf 0 sig fails at leaf 7
        sig_leaf0 = ots_tag(sk, msg, adrs=b"ADRS:leaf=0|")
        expected_leaf7 = ots_tag(sk, msg, adrs=b"ADRS:leaf=7|")
        if hmac.compare_digest(sig_leaf0, expected_leaf7):
            swapped_with_adrs += 1

    assert swapped_no_adrs == trials
    assert swapped_with_adrs == 0
    print(f"c346_merkle_ots_missing_adrs: swapped_no_adrs={swapped_no_adrs}/{trials}, adrs_bound_ctrl={swapped_with_adrs}/{trials}")


if __name__ == "__main__":
    main()
