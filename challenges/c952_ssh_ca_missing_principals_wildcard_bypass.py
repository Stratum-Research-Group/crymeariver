#!/usr/bin/env python3
"""
C952: SSH CA Certificate Empty-Principals / Wildcard Bypass
===========================================================
In OpenSSH CA certificates, an empty principals list (or wildcard '*')
allows a certificate to authenticate as any user (including root).
Control: requiring target_user in principals and rejecting empty/wildcard
lists blocks lateral privilege escalation (0/5).

Primitive : ssh ca missing principals wildcard bypass
Technique : C952: SSH CA Certificate Empty-Principals / Wildcard Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c952_ssh_ca_missing_principals_wildcard_bypass.py
Control   : requiring target_user in principals and rejecting empty/wildcard
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def auth_vuln(principals: list[str], target_user: str) -> bool:
    return (not principals) or ("*" in principals) or (target_user in principals)


def auth_strict(principals: list[str], target_user: str) -> bool:
    if not principals or "*" in principals:
        return False
    return target_user in principals


def main() -> dict[str, int]:
    rng = seeded_rng(10952)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        empty_principals: list[str] = []
        if auth_vuln(empty_principals, "root"):
            recovered += 1
        if auth_strict(empty_principals, "root"):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C952 SSH CA Principals Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
