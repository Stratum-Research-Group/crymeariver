#!/usr/bin/env python3
"""
C543: ZK-SNARK Underconstrained IsZero Gadget Witness Forgery
=============================================================
Omitting `out * in == 0` in Circom IsZero lets a prover claim `IsZero(5) == 1`; fix: enforce both `in * inv + out == 1` and `in * out == 0`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    Q = 1000000289; x = 5; out_fake = 1; inv_fake = 0; assert (x * inv_fake + out_fake) % Q == 1; assert (x * out_fake) % Q != 0
    print("c788_zk_snark_underconstrained_iszero_gadget: verified attack/invariant and mitigation PASS")
    return {"status": "PASS"}


if __name__ == "__main__":
    main()
