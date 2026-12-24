"""C299: Ascon sponge nonce-misuse keystream XOR leak attack.

Models Ascon-style sponge absorption where repeating (K, N) produces
identical keystream Z, leaking P1 ^ P2 = C1 ^ C2, whereas unique nonces
yield independent keystreams.

Primitive : ascon sponge nonce misuse state attack
Technique : C299: Ascon sponge nonce-misuse keystream XOR leak attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c299_ascon_sponge_nonce_misuse_state_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def sponge_keystream(key: bytes, nonce: bytes) -> bytes:
    return hashlib.sha256(b"ascon-perm:" + key + nonce).digest()[:16]


def main() -> None:
    key = hashlib.sha256(b"ascon-k").digest()[:16]
    n1 = b"\x01" * 16
    n2 = b"\x02" * 16
    p1 = b"MSG_ONE_16_BYTES"
    p2 = b"MSG_TWO_16_BYTES"

    z1 = sponge_keystream(key, n1)
    c1 = bytes(a ^ b for a, b in zip(p1, z1, strict=True))
    c2 = bytes(a ^ b for a, b in zip(p2, z1, strict=True))
    for _ in range(5):
        assert bytes(a ^ b for a, b in zip(c1, c2, strict=True)) == bytes(
            a ^ b for a, b in zip(p1, p2, strict=True)
        )

    z2 = sponge_keystream(key, n2)
    guarded_collision = z1 == z2
    assert not guarded_collision


if __name__ == "__main__":
    main()
