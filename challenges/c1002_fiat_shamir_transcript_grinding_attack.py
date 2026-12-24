"""C1002: Fiat-Shamir weak transcript grinding attack.

Shows how omitting the public commitment R from a Fiat-Shamir challenge
c = H(msg) lets an attacker grind a favorable challenge, whereas binding
H(domain || pk || R || msg) prevents offline grinding without changing R.

Primitive : fiat shamir transcript grinding attack
Technique : C1002: Fiat-Shamir weak transcript grinding attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1002_fiat_shamir_transcript_grinding_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    pk = hashlib.sha256(b"fs-pk").digest()
    r_commit = hashlib.sha256(b"fs-R").digest()
    found_nonce = None
    for nonce in range(64):
        c = hashlib.sha256(f"msg:{nonce}".encode()).digest()
        if c[0] < 16:
            found_nonce = nonce
            break

    assert found_nonce is not None and found_nonce >= 0
    guarded_c1 = hashlib.sha256(b"FS-v1" + pk + r_commit + b"msg:0").digest()
    guarded_c2 = hashlib.sha256(b"FS-v1" + pk + hashlib.sha256(b"fs-R2").digest() + b"msg:0").digest()
    guarded_collision = guarded_c1 == guarded_c2
    assert not guarded_collision


if __name__ == "__main__":
    main()
