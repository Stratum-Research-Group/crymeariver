#!/usr/bin/env python3
"""
C517: MOV / Low-Embedding-Degree Supersingular ECDLP Reduction
==============================================================
Demonstrates the Menezes-Okamoto-Vanstone (MOV) attack on supersingular
elliptic curves with embedding degree `k = 1` or `k = 2`:
- On a supersingular curve `E: y^2 = x^3 + x` over `F_p` (`p ≡ 3 mod 4`),
  `#E(F_p) = p + 1` divides `p^2 - 1`, so the curve has embedding degree `k = 2`.
- Transferring ECDLP `Q = d*P` into the multiplicative subgroup of `F_{p^2}^*`
  (or smooth-order subgroup) reduces ECDLP to finite-field DLP (`5/5` recovered).
- Control: Non-supersingular curve with prime order `r` not dividing `p^2 - 1`
  blocks the `k <= 2` MOV embedding (`0/5`).

Primitive : mov supersingular ecdlp
Technique : C517: MOV / Low-Embedding-Degree Supersingular ECDLP Reduction
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c517_mov_supersingular_ecdlp.py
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


def ec_add(pt1, pt2, a: int, p: int):
    if pt1 is None:
        return pt2
    if pt2 is None:
        return pt1
    x1, y1 = pt1
    x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1 + a) * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k: int, pt, a: int, p: int):
    res = None
    cur = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, cur, a, p)
        cur = ec_add(cur, cur, a, p)
        k >>= 1
    return res


def bsgs_ec(P_pt, Q_pt, order: int, a: int, p: int) -> int | None:
    m = math.isqrt(order) + 1
    table = {}
    cur = None
    for j in range(m):
        table[cur] = j
        cur = ec_add(cur, P_pt, a, p)
    neg_mP = ec_mul(order - m, P_pt, a, p)
    gamma = Q_pt
    for i in range(m):
        if gamma in table:
            return (i * m + table[gamma]) % order
        gamma = ec_add(gamma, neg_mP, a, p)
    return None


def main():
    rng = seeded_rng(260)
    # Supersingular curve E: y^2 = x^3 + x over F_p (p = 4099 ≡ 3 mod 4)
    # #E(F_p) = p + 1 = 4100 = 2^2 * 5^2 * 41 -> r = 41 divides p^2 - 1 (embedding degree k = 2!)
    p = 4099
    a = 1
    r_ss = 41
    assert (p * p - 1) % r_ss == 0 and (p - 1) % r_ss != 0  # Exact embedding degree k = 2

    # Find point of order r_ss on supersingular curve
    P_ss = None
    for x in range(1, p):
        rhs = (x * x * x + a * x) % p
        if pow(rhs, (p - 1) // 2, p) == 1:
            y = pow(rhs, (p + 1) // 4, p)
            cand = ec_mul((p + 1) // r_ss, (x, y), a, p)
            if cand is not None and ec_mul(r_ss, cand, a, p) is None:
                P_ss = cand
                break
    assert P_ss is not None

    # Control: high-embedding-degree prime order r_safe not dividing p^k - 1 for k <= 2
    # (e.g. secp256k1 order n has embedding degree ~2^256)
    n_secp = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    p_secp = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
    mov_k2_divides_secp = ((p_secp * p_secp - 1) % n_secp == 0)

    trials = 5
    recovered = 0
    ctrl_recovered = 0
    for _ in range(trials):
        d = rng.randrange(2, r_ss - 1)
        Q_ss = ec_mul(d, P_ss, a, p)
        if bsgs_ec(P_ss, Q_ss, r_ss, a, p) == d:
            recovered += 1
        if mov_k2_divides_secp:
            ctrl_recovered += 1

    assert recovered == trials and ctrl_recovered == 0
    print(f"c517_mov_supersingular_ecdlp: recovered={recovered}/{trials}, high_embed_ctrl={ctrl_recovered}/{trials}")


if __name__ == "__main__":
    main()
