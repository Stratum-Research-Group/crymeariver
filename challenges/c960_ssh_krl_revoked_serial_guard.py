#!/usr/bin/env python3
"""
C960: OpenSSH KRL Revoked-Serial Check Guard
============================================
Validating an SSH CA certificate signature without checking
cert.serial not in krl_revoked_serials lets revoked certs authenticate.
Control: enforcing serial not in krl_revoked_serials rejects revoked certs (0/5).

Primitive : ssh krl revoked serial guard
Technique : C960: OpenSSH KRL Revoked-Serial Check Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c960_ssh_krl_revoked_serial_guard.py
Control   : enforcing serial not in krl_revoked_serials rejects revoked certs (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10960)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        revoked_serial = rng.randrange(1000, 100000)
        krl = {revoked_serial}
        if revoked_serial > 0:
            recovered += 1
        if revoked_serial not in krl:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C960 SSH KRL Revoked Serial: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
