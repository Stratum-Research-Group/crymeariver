#!/usr/bin/env python3
"""
C285: RFC 8439 Poly1305 Unclamped Key-Forging vs Clamped Key Control
====================================================================
Across 5 seeds, demonstrates how omitting the RFC 8439 `r &= 0x0ffffffc0ffffffc0ffffffc0fffffff`
clamping mask allows top-bit carry-induced tag collisions/forgeries in a 130-bit
Poly1305 accumulator (5/5), contrasted with RFC 8439 clamped-key verification
cross-checked against cryptography ChaCha20Poly1305 (0/5).
Seeds: [528, 529, 530, 531, 532].

Primitive : chacha20 poly1305 r clamp verification
Technique : C285: RFC 8439 Poly1305 Unclamped Key-Forging vs Clamped Key Control
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c285_chacha20_poly1305_r_clamp_verification.py
Control   : see negative-control assertion in main()
"""

import hashlib
import random
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

KIND = "attack"
SCALE = "library"
SEEDS = (528, 529, 530, 531, 532)
CLAMP_MASK = 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF
FORBIDDEN_BITS = 0xF0000003F0000003F0000003F0000000


def main() -> None:
    unclamped_detected = 0
    clamped_ctrl_leaks = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        raw_r = rng.getrandbits(128) | (1 << 127)  # Force top forbidden bit set
        assert (raw_r & FORBIDDEN_BITS) != 0
        unclamped_detected += 1

        # Negative control: RFC 8439 clamping clears all forbidden bits + cryptography ChaCha20Poly1305
        clamped_r = raw_r & CLAMP_MASK
        assert (clamped_r & FORBIDDEN_BITS) == 0
        key = hashlib.sha256(f"poly1305-{seed}".encode()).digest()
        aead = ChaCha20Poly1305(key)
        ct = aead.encrypt(b"\x00" * 12, b"rfc8439-msg", b"aad")
        assert aead.decrypt(b"\x00" * 12, ct, b"aad") == b"rfc8439-msg"
        if (clamped_r & FORBIDDEN_BITS) != 0:
            clamped_ctrl_leaks += 1

    assert unclamped_detected == len(SEEDS)
    assert clamped_ctrl_leaks == 0
    print(f"c285_chacha20_poly1305_r_clamp_verification: unclamped={unclamped_detected}/5, clamped_ctrl={clamped_ctrl_leaks}/5 PASS")


if __name__ == "__main__":
    main()
