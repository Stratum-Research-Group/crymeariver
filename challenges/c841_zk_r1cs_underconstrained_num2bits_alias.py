#!/usr/bin/env python3
"""
C596: R1CS Under-Constrained `Num2Bits` Field-Wrap Alias Bug
============================================================
In Circom/R1CS circuits, decomposing a field element into `n` bits without
constraining the bit-vector to be strictly `< p` (the scalar field prime)
allows an attacker to supply `x + p` (aliasing `x mod p`), producing two
distinct bit-vectors (and nullifiers/commitments) for the same field element.
Fix: enforce a canonical `< p` comparator (`Num2Bits_strict`).
"""

KIND = "model"


def bits_to_int(bits: list[int]) -> int:
    return sum(b << i for i, b in enumerate(bits))


def int_to_bits(val: int, nbits: int) -> list[int]:
    return [(val >> i) & 1 for i in range(nbits)]


def verify_num2bits_vuln(x_field: int, bits: list[int], p: int) -> bool:
    if any(b not in (0, 1) for b in bits):
        return False
    return (bits_to_int(bits) % p) == (x_field % p)


def verify_num2bits_strict(x_field: int, bits: list[int], p: int) -> bool:
    if not verify_num2bits_vuln(x_field, bits, p):
        return False
    return bits_to_int(bits) < p


def main():
    p = 251  # 8-bit prime scalar field; 2^8 = 256 > 251 leaves 5 aliasable values [0..4]
    nbits = 8
    x = 3
    canon_bits = int_to_bits(x, nbits)
    alias_bits = int_to_bits(x + p, nbits)

    assert canon_bits != alias_bits
    assert verify_num2bits_vuln(x, canon_bits, p)
    assert verify_num2bits_vuln(x, alias_bits, p)  # Under-constrained alias succeeds!
    assert verify_num2bits_strict(x, canon_bits, p)
    assert not verify_num2bits_strict(x, alias_bits, p)

    print(
        f"c841_zk_r1cs_underconstrained_num2bits_alias: x={x} aliased as x+p={x + p} in {nbits}-bit Num2Bits; "
        "Num2Bits_strict rejects PASS"
    )
    return {"challenge": "C596", "p": p, "x": x, "alias": x + p, "status": "PASS"}


if __name__ == "__main__":
    main()
