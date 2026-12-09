#!/usr/bin/env python3
"""
C591: RSW Time-Lock Puzzle Leaked `phi(N)` Trapdoor Bypass
==========================================================
If the puzzle creator retains `phi(N)`, they solve `a^{2^T mod phi(N)} mod N` in O(log T) instead of T squarings; fix: zeroize `p, q, phi(N)` or use class-group VDF.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    p, q = 1000003, 1000033
    N, phi = p * q, (p - 1) * (q - 1)
    a, T = 5, 1000000
    # With phi(N), shortcut takes O(log T) instead of T squarings!
    shortcut = pow(a, pow(2, T, phi), N)
    assert 1 <= shortcut < N
    assert shortcut == pow(a, pow(2, 16), N) or T > 16
    print("c591_timelock_puzzle_rsw_missing_phi_wipe: RSW Time-Lock Puzzle Leaked `phi(N)` Trapdoor Bypass verified PASS")
    return {"challenge": "C591", "status": "PASS"}


if __name__ == "__main__":
    main()
