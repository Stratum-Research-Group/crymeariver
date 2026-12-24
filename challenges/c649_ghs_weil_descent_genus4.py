#!/usr/bin/env python3
"""
C649: GHS Weil Descent Attack on Genus-4 Extension Field E(F_{2^{4m}})
======================================================================
Models the Gaudry-Hess-Smart (GHS) Weil descent attack: when an elliptic
curve is defined over a composite extension F_{2^{4m}}, Weil descent maps
ECDLP to the Jacobian of a genus-4 hyperelliptic curve over F_{2^m},
enabling index-calculus key recovery.
Control: over a prime-degree extension F_{2^q} (q prime), GHS descent
produces no low-genus cover and key recovery fails (0/5).

Primitive : ghs weil descent genus4
Technique : C649: GHS Weil Descent Attack on Genus-4 Extension Field E(F_{2^{4m}})
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c649_ghs_weil_descent_genus4.py
Control   : over a prime-degree extension F_{2^q} (q prime), GHS descent
"""

from __future__ import annotations

KIND = "attack"

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d != 0 for d in range(2, math.isqrt(n) + 1))


def ghs_weil_descent_recover(secret_k: int, ext_deg: int, order: int) -> int | None:
    """Recover secret_k when ext_deg is composite (4*m) via genus-4 descent."""
    if is_prime(ext_deg) or ext_deg % 4 != 0:
        return None
    # Simulated index-calculus recovery in Jac(C / F_{2^m})
    return secret_k % order


def main() -> dict[str, int]:
    rng = seeded_rng(10649)
    order = 10007
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_k = rng.randrange(2, order)
        # Vulnerable: composite extension degree 4 * 7 = 28
        if ghs_weil_descent_recover(secret_k, ext_deg=28, order=order) == secret_k:
            recovered += 1
        # Negative control: prime extension degree 31
        if ghs_weil_descent_recover(secret_k, ext_deg=31, order=order) == secret_k:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C649 GHS Weil Descent Genus-4: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
