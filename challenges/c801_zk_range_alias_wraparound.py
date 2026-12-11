#!/usr/bin/env python3
"""C556 [MODEL]: ZK Range-Check Bit-Decomposition Field-Wraparound (AliasCheck)."""

KIND = "model"


def verify_canonical_254(bits: list[int], r: int) -> bool:
    if len(bits) != 254 or any(b not in (0, 1) for b in bits):
        return False
    val = sum(b << i for i, b in enumerate(bits))
    return val < r


def main():
    r = 21888242871839275222246405745257275088548364400416034343698204186575808495617
    bad_bits = [(r >> i) & 1 for i in range(254)]
    assert not verify_canonical_254(bad_bits, r)
    good_bits = [((r - 1) >> i) & 1 for i in range(254)]
    assert verify_canonical_254(good_bits, r)
    print("C556 ZK AliasCheck: canonical < r bit-decomposition enforced PASS")


if __name__ == "__main__":
    main()
