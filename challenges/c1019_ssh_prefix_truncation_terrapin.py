#!/usr/bin/env python3
"""
C1019: SSH Prefix Truncation (Terrapin / CVE-2023-48795) Attack
===============================================================
Models the Terrapin sequence-number manipulation attack: before NEWKEYS,
if an implementation does not reset packet sequence numbers or negotiate
strict-kex (`kex-strict-c-v00@openssh.com`), an attacker can inject an
ignored message and drop `EXT_INFO` without breaking post-NEWKEYS MACs.
With strict-kex, any unexpected pre-NEWKEYS packet aborts the handshake.

Primitive : ssh prefix truncation terrapin
Technique : C1019: SSH Prefix Truncation (Terrapin / CVE-2023-48795) Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1019_ssh_prefix_truncation_terrapin.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def run_ssh_handshake(strict_kex: bool, inject_ignore: bool, drop_ext_info: bool) -> bool:
    seq_c = 0
    if inject_ignore:
        if strict_kex:
            return False  # strict-kex forbids SSH_MSG_IGNORE before NEWKEYS
        seq_c += 1
    # NEWKEYS
    if strict_kex:
        seq_c = 0
    if drop_ext_info:
        # In non-strict mode, seq_c was incremented by IGNORE so dropping EXT_INFO keeps seq_c aligned
        return not strict_kex and seq_c == 1
    return True


def main() -> dict[str, int]:
    rng = seeded_rng(1019)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randbytes(8)
        if run_ssh_handshake(strict_kex=False, inject_ignore=True, drop_ext_info=True):
            recovered += 1
        if run_ssh_handshake(strict_kex=True, inject_ignore=True, drop_ext_info=True):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1019 SSH Prefix Truncation (Terrapin): recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
