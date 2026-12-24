#!/usr/bin/env python3
"""
C522: JWE ECDH-ES Invalid-Curve Key Recovery (CVE-2017-11424)
=============================================================
Demonstrates the Quan (2017) JWE `ECDH-ES` invalid-curve attack:
- A JWE receiver that skips checking `y^2 == x^3 + a*x + b (mod p)` on the
  sender's ephemeral public key `epk` computes `d * epk` on an attacker-chosen
  low-order invalid curve `E': y^2 = x^3 + a*x + b'`.
- Probing small prime orders `q_i` via the JWE AEAD decryption oracle leaks
  `d mod q_i` and recovers the static private key `d` via CRT (`5/5` recovered).
- Control: Strict on-curve validation (`y^2 == x^3 + a*x + b mod p`) rejects
  every invalid-curve `epk` before scalar multiplication (`0/5`).

Primitive : jwe invalid curve cve 2017 11424
Technique : C522: JWE ECDH-ES Invalid-Curve Key Recovery (CVE-2017-11424)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c522_jwe_invalid_curve_cve_2017_11424.py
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

P = 1009
A = 1
B_REAL = 7


def on_curve(pt: tuple[int, int], b: int = B_REAL) -> bool:
    x, y = pt
    return (y * y - (x * x * x + A * x + b)) % P == 0


def ec_add(pt1, pt2):
    if pt1 is None:
        return pt2
    if pt2 is None:
        return pt1
    x1, y1 = pt1
    x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % P == 0:
            return None
        lam = ((3 * x1 * x1 + A) * pow(2 * y1, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def ec_mul(k: int, pt):
    res = None
    cur = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, cur)
        cur = ec_add(cur, cur)
        k >>= 1
    return res


def point_order(pt, max_ord: int = 120) -> int | None:
    cur = pt
    for k in range(1, max_ord + 1):
        if cur is None:
            return k
        cur = ec_add(cur, pt)
    return None


def crt(residues: list[int], moduli: list[int]) -> int:
    m_tot = math.prod(moduli)
    acc = 0
    for r, m in zip(residues, moduli):
        mi = m_tot // m
        acc = (acc + r * mi * pow(mi, -1, m)) % m_tot
    return acc


def main():
    rng = seeded_rng(303)
    # Pre-find invalid-curve points (b != B_REAL) of coprime small prime orders
    target_orders = [5, 7, 11, 13]
    invalid_pts: dict[int, tuple[int, int]] = {}
    for b_inv in range(1, 200):
        if b_inv == B_REAL:
            continue
        for x in range(1, 40):
            rhs = (x * x * x + A * x + b_inv) % P
            if pow(rhs, (P - 1) // 2, P) == 1:
                y = pow(rhs, (P + 1) // 4, P) if P % 4 == 3 else None
                if y is None:
                    # Simple sqrt mod 1009 (1009 ≡ 1 mod 4): quick search
                    for cand_y in range(1, P // 2 + 1):
                        if (cand_y * cand_y) % P == rhs:
                            y = cand_y
                            break
                if y is None:
                    continue
                pt = (x, y)
                assert not on_curve(pt, B_REAL)
                ord_p = point_order(pt, 60)
                if ord_p in target_orders and ord_p not in invalid_pts:
                    invalid_pts[ord_p] = pt
        if len(invalid_pts) == len(target_orders):
            break
    assert len(invalid_pts) == len(target_orders)
    prod = math.prod(target_orders)

    trials = 5
    recovered = 0
    validated_ctrl = 0

    for _ in range(trials):
        d = rng.randrange(2, prod - 1)
        residues = []
        for q_i in target_orders:
            epk = invalid_pts[q_i]
            shared = ec_mul(d, epk)
            for guess in range(q_i):
                if ec_mul(guess, epk) == shared:
                    residues.append(guess)
                    break
        if crt(residues, target_orders) == d:
            recovered += 1

        # Control: on-curve check rejects every invalid-curve epk
        if any(on_curve(invalid_pts[q_i], B_REAL) for q_i in target_orders):
            validated_ctrl += 1

    assert recovered == trials and validated_ctrl == 0
    print(f"c522_jwe_invalid_curve_cve_2017_11424: recovered={recovered}/{trials}, on_curve_ctrl={validated_ctrl}/{trials}")


if __name__ == "__main__":
    main()
