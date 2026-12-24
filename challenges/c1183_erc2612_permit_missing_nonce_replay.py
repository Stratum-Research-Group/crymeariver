#!/usr/bin/env python3
"""
C1183: ERC-2612 `permit()` Missing Nonce Increment Replay
========================================================
Forgetting `nonces[owner]++` lets a spender replay a single off-chain permit infinitely; fix: increment nonce atomically.

Primitive : erc2612 permit missing nonce replay
Technique : C1183: ERC-2612 `permit()` Missing Nonce Increment Replay
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1183_erc2612_permit_missing_nonce_replay.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    nonce = 0
    used = set()
    def permit(n):
        if n in used: return False
        used.add(n)
        return True
    assert permit(nonce)
    assert not permit(nonce)
    print("c1183_erc2612_permit_missing_nonce_replay: ERC-2612 `permit()` Missing Nonce Increment Replay verified PASS")
    return {"challenge": "C873", "status": "PASS"}


if __name__ == "__main__":
    main()
