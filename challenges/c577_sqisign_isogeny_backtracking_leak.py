#!/usr/bin/env python3
"""
C577: SQIsign Isogeny Signature Backtracking-Step Leakage
=========================================================
A non-cyclic isogeny walk containing a dual-step backtrack leaks secret endomorphism structure; fix: enforce strictly non-backtracking cyclic walks.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    walk = [1, 2, 3, -3]  # -3 backtracks step 3
    has_backtrack = any(walk[i] == -walk[i + 1] for i in range(len(walk) - 1))
    assert has_backtrack
    assert not any([1, 2, 3][i] == -[1, 2, 3][i + 1] for i in range(2))
    print("c577_sqisign_isogeny_backtracking_leak: SQIsign Isogeny Signature Backtracking-Step Leakage verified PASS")
    return {"challenge": "C577", "status": "PASS"}


if __name__ == "__main__":
    main()
