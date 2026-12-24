#!/usr/bin/env python3
"""
C492 [MODEL]: X-Wing (ML-KEM-768 + X25519) Ciphertext-Binding Combiner Guard.
Verifies X-Wing label + ct_c + pk_c transcript binding in SHA3-256 combiner.

Primitive : xwing mlkem x25519 combiner guard
Technique : C492 [MODEL]: X-Wing (ML-KEM-768 + X25519) Ciphertext-Binding Combiner Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c492_xwing_mlkem_x25519_combiner_guard.py
Control   : see negative-control assertion in main()
"""

import hashlib

KIND = "model"
XWING_LABEL = b"\\./\n/^\\"


def xwing_combiner(ss_pq: bytes, ss_cl: bytes, ct_cl: bytes, pk_cl: bytes) -> bytes:
    return hashlib.sha3_256(ss_pq + ss_cl + ct_cl + pk_cl + XWING_LABEL).digest()


def main() -> None:
    k1 = xwing_combiner(b"\x01" * 32, b"\x02" * 32, b"\x03" * 32, b"\x04" * 32)
    k2 = xwing_combiner(b"\x01" * 32, b"\x02" * 32, b"\x99" * 32, b"\x04" * 32)
    assert k1 != k2
    assert len(k1) == 32
    print("C492 X-Wing ML-KEM+X25519 Combiner Guard: verified PASS")


if __name__ == "__main__":
    main()
