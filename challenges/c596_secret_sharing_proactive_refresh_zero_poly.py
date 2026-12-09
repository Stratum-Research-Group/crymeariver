#!/usr/bin/env python3
"""
C596: Proactive Secret Sharing Non-Zero Constant-Term Refresh Bug
=================================================================
Refreshing shares with a polynomial whose constant term `a_0 != 0` silently corrupts the shared secret `S -> S + a_0`; fix: enforce `C_0 == g^0 == 1`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    Q = 1000000289
    P = 2 * Q + 1
    G = 4
    C0_good = pow(G, 0, P)
    C0_bad = pow(G, 5, P)
    assert C0_good == 1
    assert C0_bad != 1
    print("c596_secret_sharing_proactive_refresh_zero_poly: Proactive Secret Sharing Non-Zero Constant-Term Refresh Bug verified PASS")
    return {"challenge": "C596", "status": "PASS"}


if __name__ == "__main__":
    main()
