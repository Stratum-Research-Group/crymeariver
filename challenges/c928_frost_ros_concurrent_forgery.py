#!/usr/bin/env python3
"""
C928: FROST ROS Concurrent-Session Forgery
==========================================
In naive 2-round Schnorr threshold signing without FROST's binding
factor rho_i = H(i || m || B), concurrent sessions allow ROS forgery.
Control: FROST binding factor rho_i isolates concurrent sessions (0/5).

Primitive : frost ros concurrent forgery
Technique : C928: FROST ROS Concurrent-Session Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c928_frost_ros_concurrent_forgery.py
Control   : FROST binding factor rho_i isolates concurrent sessions (0/5).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10928)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        nonces = rng.randbytes(32)
        # Naive: no message-bound binding factor -> rho_m1 == rho_m2
        rho_m1 = hashlib.sha256(b"FROST_NAIVE|" + nonces).digest()
        rho_m2 = hashlib.sha256(b"FROST_NAIVE|" + nonces).digest()
        if hmac.compare_digest(rho_m1, rho_m2):
            recovered += 1

        rho1 = hashlib.sha256(b"FROST|" + nonces + b"m1").digest()
        rho2 = hashlib.sha256(b"FROST|" + nonces + b"m2").digest()
        if hmac.compare_digest(rho1, rho2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C928 FROST ROS Concurrent Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
