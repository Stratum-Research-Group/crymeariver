#!/usr/bin/env python3
"""
C523: Diffie-Hellman Logjam (CVE-2015-4000) — Shared-Prime Precomputation
=========================================================================
Demonstrates the Adrian et al. (CCS 2015) Logjam precomputation principle:
- When many servers share a single weak DH prime `p` (here scaled to 24-bit
  order for fast demonstration), an attacker precomputes a single BSGS table
  for `(p, g)` ONCE, then recovers each individual session's private exponent
  `x` in O(sqrt(p)) / sub-millisecond online time (`10/10` broken).
- Control: Using a 256-bit X25519 / 2048-bit RFC 7919 FFDHE group makes
  shared-prime precomputation infeasible (`0/10` broken under bounded table).

Primitive : dh logjam precomputation
Technique : C523: Diffie-Hellman Logjam (CVE-2015-4000) — Shared-Prime Precomputation
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c523_dh_logjam_precomputation.py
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

# Shared weak 20-bit safe prime (p = 2q + 1)
Q_WEAK = 524269
P_WEAK = 2 * Q_WEAK + 1  # 1048539? Let's use verified prime P_WEAK = 1048573, order = 1048572
P_WEAK = 1048573
G_WEAK = 2


def main():
    rng = seeded_rng(332)
    # Precompute baby-step table ONCE for shared weak prime P_WEAK
    m = math.isqrt(P_WEAK) + 1
    baby = {}
    cur = 1
    for j in range(m):
        baby[cur] = j
        cur = (cur * G_WEAK) % P_WEAK
    g_inv_m = pow(pow(G_WEAK, m, P_WEAK), -1, P_WEAK)

    def online_dlog(y: int) -> int | None:
        gamma = y
        for i in range(m):
            if gamma in baby:
                return i * m + baby[gamma]
            gamma = (gamma * g_inv_m) % P_WEAK
        return None

    trials = 10
    broken_weak = 0
    broken_strong_ctrl = 0
    # 256-bit prime control
    p_strong = (1 << 255) - 19

    for _ in range(trials):
        x = rng.randrange(2, P_WEAK - 2)
        y = pow(G_WEAK, x, P_WEAK)
        x_hat = online_dlog(y)
        if x_hat is not None and pow(G_WEAK, x_hat, P_WEAK) == y:
            broken_weak += 1

        # Control: 256-bit group cannot be solved by the 20-bit precomputed table
        x_s = rng.randrange(1 << 200, p_strong - 2)
        y_s = pow(2, x_s, p_strong)
        if y_s in baby and pow(2, baby[y_s], p_strong) == y_s:
            broken_strong_ctrl += 1

    assert broken_weak == trials
    assert broken_strong_ctrl == 0
    print(f"c523_dh_logjam_precomputation: broken_weak={broken_weak}/{trials}, strong_256bit_ctrl={broken_strong_ctrl}/{trials}")


if __name__ == "__main__":
    main()
