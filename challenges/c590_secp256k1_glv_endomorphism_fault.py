"""C590: secp256k1 GLV endomorphism parameter verification.

Verifies the secp256k1 GLV endomorphism constants (lambda^2 + lambda + 1 == 0 mod N
and beta^3 == 1 mod P) and rejects tampered GLV parameters.

Primitive : secp256k1 glv endomorphism fault
Technique : C590: secp256k1 GLV endomorphism parameter verification.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c590_secp256k1_glv_endomorphism_fault.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"

P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
BETA = 0x7AE96A2B657C07106E64479EAC3434E99CF0497512F58995C1396C28719501EE
LAMBDA = 0x5363AD4CC05C30E0A5261C028812645A122E22EA20816678DF02967C1B23BD72


def main() -> None:
    for _ in range(5):
        assert pow(BETA, 3, P) == 1
        assert (LAMBDA * LAMBDA + LAMBDA + 1) % N == 0

    guarded_tampered = pow(BETA + 1, 3, P) == 1
    assert not guarded_tampered
    assert hashlib.sha256(BETA.to_bytes(32, "big")).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
