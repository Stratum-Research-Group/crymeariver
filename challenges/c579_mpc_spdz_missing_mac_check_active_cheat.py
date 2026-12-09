#!/usr/bin/env python3
"""
C579: SPDZ Dishonest-Majority MPC Missing Global MAC Check
==========================================================
Omitting the final `alpha * y - m == 0` MAC check lets a malicious party add arbitrary deltas to the MPC output; fix: always run SPDZ MAC check before opening.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    Q = 1000000289
    alpha, y = 77777, 12345
    mac = (alpha * y) % Q
    y_cheat = (y + 1) % Q
    assert (alpha * y - mac) % Q == 0
    assert (alpha * y_cheat - mac) % Q != 0
    print("c579_mpc_spdz_missing_mac_check_active_cheat: SPDZ Dishonest-Majority MPC Missing Global MAC Check verified PASS")
    return {"challenge": "C579", "status": "PASS"}


if __name__ == "__main__":
    main()
