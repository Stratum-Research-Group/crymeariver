#!/usr/bin/env python3
"""C728 [MODEL]: Circom/Noir Under-Constrained Division-by-Zero Witness."""

KIND = "model"


def safe_inv_constraint(x: int, inv: int, out: int, p: int) -> bool:
    return (x * inv - 1 + out) % p == 0 and (x * out) % p == 0


def main():
    p = 101
    assert safe_inv_constraint(0, 0, 1, p)
    assert not safe_inv_constraint(0, 0, 0, p)
    assert safe_inv_constraint(5, pow(5, -1, p), 0, p)
    print("C728 Circom IsZero/Div-by-Zero: constrained inverse witness PASS")


if __name__ == "__main__":
    main()
