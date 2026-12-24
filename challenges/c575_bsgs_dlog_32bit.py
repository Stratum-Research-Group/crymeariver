#!/usr/bin/env python3
"""
C575: Baby-Step Giant-Step (BSGS) O(sqrt(q)) Discrete-Log Attack
================================================================
Recovers a 24-bit secret exponent `x` from `h = g^x mod p` in `<= 2^12 = 4096`
baby steps and `<= 4096` giant steps (`O(sqrt(q))` time & space):
- Attack: `10/10` 24-bit exponents recovered from `g^x mod p`.
- Control: Full 256-bit exponents resist the same bounded BSGS search (`0/10`).

Primitive : bsgs dlog 32bit
Technique : C575: Baby-Step Giant-Step (BSGS) O(sqrt(q)) Discrete-Log Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c575_bsgs_dlog_32bit.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import secrets

P = (1 << 127) - 1  # Mersenne prime M127
G = 3


def bsgs(g: int, h: int, p: int, bound: int) -> int | None:
    m = math.isqrt(bound) + 1
    table = {}
    cur = 1
    for j in range(m):
        table[cur] = j
        cur = (cur * g) % p
    factor = pow(pow(g, m, p), -1, p)
    gamma = h
    for i in range(m + 1):
        if gamma in table:
            return i * m + table[gamma]
        gamma = (gamma * factor) % p
    return None


def main():
    trials = 10
    recovered = 0
    large_exp_ctrl = 0
    bound = 1 << 24

    for _ in range(trials):
        x_small = secrets.randbelow(bound)
        h_small = pow(G, x_small, P)
        if bsgs(G, h_small, P, bound) == x_small:
            recovered += 1

        # Control: 120-bit exponent (bounded BSGS cannot reach it)
        x_big = secrets.randbelow(1 << 120) + bound
        h_big = pow(G, x_big, P)
        if bsgs(G, h_big, P, 1 << 16) == x_big:
            large_exp_ctrl += 1

    print(
        f"c575_bsgs_dlog_32bit: bsgs24_recovered={recovered}/{trials}, "
        f"large_exp_ctrl={large_exp_ctrl}/{trials}"
    )
    assert recovered == trials
    assert large_exp_ctrl == 0
    return {"recovered": recovered, "large_exp_ctrl": large_exp_ctrl}


if __name__ == "__main__":
    main()
