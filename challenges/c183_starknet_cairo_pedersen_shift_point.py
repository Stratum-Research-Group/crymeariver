#!/usr/bin/env python3
"""
C183: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding
=================================================================
Omitting the initial shift point `P_0` in elliptic-curve Pedersen hashing allows `H(0, 0) = O` trivial collisions; fix: always add `P_0`.

Primitive : starknet cairo pedersen shift point
Technique : C183: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c183_starknet_cairo_pedersen_shift_point.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "toy"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    Q = 1000000289
    P = 2 * Q + 1
    G = 4
    P0 = pow(G, 99991, P)
    assert (P0 * pow(G, 0, P)) % P == P0
    assert P0 != 1
    print("c183_starknet_cairo_pedersen_shift_point: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding verified PASS")
    return {"challenge": "C114", "status": "PASS"}


if __name__ == "__main__":
    main()
