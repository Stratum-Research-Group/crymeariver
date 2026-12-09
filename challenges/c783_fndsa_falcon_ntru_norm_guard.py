#!/usr/bin/env python3
"""
C783 [MODEL]: FN-DSA (Falcon-512/1024) NTRU Signature L2 Norm-Bound Guard.
Verifies exact squared L2 norm ||(s1, s2)||_2^2 <= floor(beta^2) for Falcon-512.
"""

KIND = "model"
FALCON512_BETA2 = 34034726


def verify_fndsa_norm(s1: list[int], s2: list[int], beta2: int = FALCON512_BETA2) -> bool:
    if len(s1) != len(s2) or not s1:
        return False
    norm2 = sum(x * x for x in s1) + sum(y * y for y in s2)
    return 0 < norm2 <= beta2


def main() -> None:
    assert verify_fndsa_norm([100, -200, 50], [30, -40, 10])
    assert not verify_fndsa_norm([6000, 0, 0], [0, 0, 0])
    print("C783 FN-DSA Falcon L2 Norm-Bound Guard: verified PASS")


if __name__ == "__main__":
    main()
