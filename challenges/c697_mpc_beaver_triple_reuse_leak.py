#!/usr/bin/env python3
"""
C697: MPC Beaver Multiplication Triple Reuse Leakage
====================================================
In Beaver-triple MPC multiplication, parties open `d = x - a` and `e = y - b`.
If the same triple `(a, b, c)` is reused for a second multiplication `(x2, y2)`,
observing `d1 = x1 - a` and `d2 = x2 - a` immediately leaks `x2 - x1 = d2 - d1`!
Fix: strictly consume each Beaver triple once.
"""

KIND = "model"


def main():
    p = 10007
    a = 1919
    x1, x2 = 500, 1234
    d1 = (x1 - a) % p
    d2 = (x2 - a) % p
    # Reused triple leaks exact secret difference x2 - x1!
    assert (d2 - d1) % p == (x2 - x1) % p

    # Fresh triple a2 hides x2 - x1
    a2 = 7777
    d2_fresh = (x2 - a2) % p
    assert (d2_fresh - d1) % p != (x2 - x1) % p
    print("c697_mpc_beaver_triple_reuse_leak: reused Beaver triple leaked exact x2-x1; fresh triple hides PASS")
    return {"challenge": "C697", "status": "PASS"}


if __name__ == "__main__":
    main()
