#!/usr/bin/env python3
"""
C1295: Multisig / Threshold Quorum Duplicate-Signer Bypass vs. Unique-Signer Set
===============================================================================
Demonstrates why a `t`-of-`n` multisig verifier MUST deduplicate signer
identities before checking `count >= t`:
- If a verifier checks `len(sigs) >= 3 and all(verify(pk, sig) for pk, sig in sigs)`
  without enforcing distinct signers, a single compromised signer submits their
  own valid signature 3 times to bypass a `3`-of-`5` quorum (`20/20` bypassed).
- Control: Counting `len({pk for pk, sig in sigs if verify(pk, sig)}) >= 3`
  rejects `100%` of duplicated-signer submissions (`0/20`).

Primitive : multisig duplicate signer quorum
Technique : C1295: Multisig / Threshold Quorum Duplicate-Signer Bypass vs. Unique-Signer Set
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1295_multisig_duplicate_signer_quorum.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def verify_multisig(msg: bytes, submissions: list[tuple[bytes, object, bytes]], threshold: int, *, dedup: bool) -> bool:
    valid_ids = []
    for pk_bytes, pk_obj, sig in submissions:
        try:
            pk_obj.verify(sig, msg)
            valid_ids.append(pk_bytes)
        except Exception:
            return False
    count = len(set(valid_ids)) if dedup else len(valid_ids)
    return count >= threshold


def main():
    rng = seeded_rng(377)
    trials = 20
    bypassed_no_dedup = 0
    bypassed_dedup = 0

    for i in range(trials):
        sk1 = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        pk1 = sk1.public_key()
        pk1_b = pk1.public_bytes_raw()
        msg = f"treasury-spend-{i}".encode()
        sig1 = sk1.sign(msg)

        # Single compromised signer duplicates their valid signature 3 times!
        dup_subs = [(pk1_b, pk1, sig1)] * 3
        if verify_multisig(msg, dup_subs, threshold=3, dedup=False):
            bypassed_no_dedup += 1
        if verify_multisig(msg, dup_subs, threshold=3, dedup=True):
            bypassed_dedup += 1

    assert bypassed_no_dedup == trials
    assert bypassed_dedup == 0
    print(f"c1295_multisig_duplicate_signer_quorum: bypassed={bypassed_no_dedup}/{trials}, unique_quorum_ctrl={bypassed_dedup}/{trials}")


if __name__ == "__main__":
    main()
