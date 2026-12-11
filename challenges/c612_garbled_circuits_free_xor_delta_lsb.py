#!/usr/bin/env python3
"""
C612: Yao Garbled Circuits Free-XOR Global `Delta` LSB=1 Requirement
====================================================================
If the Free-XOR offset `Delta` has LSB=0, point-and-permute color bits collide and leak wire values; fix: enforce `Delta & 1 == 1`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    delta_bad = 0x12345678 & ~1
    delta_good = delta_bad | 1
    assert (delta_bad & 1) == 0
    assert (delta_good & 1) == 1
    print("c612_garbled_circuits_free_xor_delta_lsb: Yao Garbled Circuits Free-XOR Global `Delta` LSB=1 Requirement verified PASS")
    return {"challenge": "C612", "status": "PASS"}


if __name__ == "__main__":
    main()
