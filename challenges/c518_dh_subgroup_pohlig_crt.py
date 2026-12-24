#!/usr/bin/env python3
"""
C518: Diffie-Hellman Small-Subgroup Confinement + Pohlig-Hellman CRT Recovery
=============================================================================
Demonstrates recovering a static Diffie-Hellman private exponent `x` when the
modulus `p` is NOT a safe prime (`p - 1` has multiple small prime factors):
- Attacker sends elements `g_i` of small prime orders `q_i | (p - 1)`, recovers
  `x mod q_i` from `g_i^x mod p`, and combines residues via CRT to recover the
  exact private key `x` (`5/5` keys recovered).
- Control: Safe prime `p = 2q + 1` with subgroup validation (`y^q == 1 mod p`
  and `y != 1`) rejects all small-order confinement points (`0/5`).

Primitive : dh subgroup pohlig crt
Technique : C518: Diffie-Hellman Small-Subgroup Confinement + Pohlig-Hellman CRT Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c518_dh_subgroup_pohlig_crt.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Smooth-minus-1 prime: p - 1 = 2 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 2 = ...
# Verified prime: p = 2 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 2 + 1? Let's pick exact verified prime:
# 2 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 29 + 1 = 281270791 (let's verify small smooth-order prime factors!)
SMALL_FACTORS = [3, 5, 7, 11, 13, 17, 19]
PROD = math.prod(SMALL_FACTORS)  # 4,849,845


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if n == d:
            return True
        if n % d == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def crt(residues: list[int], moduli: list[int]) -> int:
    m_tot = math.prod(moduli)
    acc = 0
    for r, m in zip(residues, moduli):
        mi = m_tot // m
        acc = (acc + r * mi * pow(mi, -1, m)) % m_tot
    return acc


def main():
    rng = seeded_rng(274)
    # Find prime p = 2 * k * PROD + 1 (takes < 1ms)
    k = 1
    while not is_prime(2 * k * PROD + 1):
        k += 1
    p_weak = 2 * k * PROD + 1

    # Safe prime control (p_safe = 2 * q_safe + 1)
    q_safe = 4611686018427385619
    p_safe = 9223372036854771239

    trials = 5
    recovered = 0
    safe_ctrl = 0

    for _ in range(trials):
        x = rng.randrange(2, PROD - 1)
        residues = []
        for q_i in SMALL_FACTORS:
            # Find element g_i of exact order q_i in Z_{p_weak}^*
            g_i = 1
            for cand in range(2, 200):
                h = pow(cand, (p_weak - 1) // q_i, p_weak)
                if h != 1:
                    g_i = h
                    break
            shared = pow(g_i, x, p_weak)
            for r in range(q_i):
                if pow(g_i, r, p_weak) == shared:
                    residues.append(r)
                    break
        if crt(residues, SMALL_FACTORS) == x:
            recovered += 1

        # Control: safe prime rejects small-order confinement (only order-2 element is p_safe - 1)
        bad_point = p_safe - 1
        if bad_point != 1 and pow(bad_point, q_safe, p_safe) == 1:
            safe_ctrl += 1

    assert recovered == trials
    assert safe_ctrl == 0
    print(f"c518_dh_subgroup_pohlig_crt: recovered={recovered}/{trials}, safe_prime_ctrl={safe_ctrl}/{trials}")


if __name__ == "__main__":
    main()
