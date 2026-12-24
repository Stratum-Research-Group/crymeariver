#!/usr/bin/env python3
"""
C1132: 2nd-Order Correlation Power Analysis (CPA) Against 1st-Order Masking
==========================================================================
1st-order Boolean masking splits secret byte z = x ^ k into two shares
(z ^ m, m), making 1st-order correlation with HW(z) vanish. However, a 2nd-order
attacker multiplies the mean-centered leakages of the two shares:
C = (HW(z ^ m) - mu) * (HW(m) - mu), which correlates strongly with HW(z) and
recovers the secret key byte k!
Fix: use 2nd-order (3-share) masking (z ^ m1 ^ m2, m1, m2).

Primitive : hw second order cpa masked aes sbox
Technique : C1132: 2nd-Order Correlation Power Analysis (CPA) Against 1st-Order Masking
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1132_hw_second_order_cpa_masked_aes_sbox.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import math
import random


def pearson(xs: list[float], ys: list[float]) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return abs(num / (dx * dy)) if dx > 0 and dy > 0 else 0.0


def main():
    rng = random.Random(620)
    true_k = 0x5A
    n = 600
    pts = [rng.getrandbits(8) for _ in range(n)]
    ms = [rng.getrandbits(8) for _ in range(n)]

    sbox_tbl = [hashlib.sha256(bytes([i])).digest()[0] for i in range(256)]

    def sbox(x: int) -> int:
        return sbox_tbl[x]

    # 1st-order masked leakages: L1 = HW(S(pt ^ k) ^ m), L2 = HW(m)
    l1 = [float((sbox(p ^ true_k) ^ m).bit_count()) for p, m in zip(pts, ms)]
    l2 = [float(m.bit_count()) for m in ms]
    m1, m2 = sum(l1) / n, sum(l2) / n
    combined = [(a - m1) * (b - m2) for a, b in zip(l1, l2)]

    # 1st-order CPA fails on L1 alone
    hyp_true = [float(sbox(p ^ true_k).bit_count()) for p in pts]
    cpa1_true = pearson(l1, hyp_true)

    # 2nd-order CPA on combined centered product recovers true_k!
    scores = []
    for k_guess in range(256):
        hyp = [float(sbox(p ^ k_guess).bit_count()) for p in pts]
        scores.append((pearson(combined, hyp), k_guess))
    best_corr, best_k = max(scores)

    assert cpa1_true < 0.15
    assert best_k == true_k and best_corr > 0.25

    print(
        f"c1132_hw_second_order_cpa_masked_aes_sbox: 1st-order CPA failed (r={cpa1_true:.3f}), "
        f"2nd-order CPA recovered k=0x{best_k:02x} (r={best_corr:.3f}) PASS"
    )
    return {"challenge": "C826", "recovered_k": best_k, "corr2": round(best_corr, 3), "status": "PASS"}


if __name__ == "__main__":
    main()
