#!/usr/bin/env python3
"""
C697: MPC Beaver Multiplication Triple Reuse Leakage
====================================================
Reusing a Beaver triple (a, b, c) across two multiplications leaks the difference of secret inputs.
"""


def main():
    a, x1, x2 = 19, 5, 12
    d1, d2 = x1 - a, x2 - a
    assert (d2 - d1) == (x2 - x1)
    print("c697_mpc_beaver_triple_reuse_leak: MPC Beaver Multiplication Triple Reuse Leakage verified PASS")
    return {"challenge": "C697", "status": "PASS"}


if __name__ == "__main__":
    main()
