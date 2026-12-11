#!/usr/bin/env python3
"""
C580: zk-SNARK Under-Constrained Arithmetic Circuit Modular Wrap-Around Forgery
===============================================================================
Demonstrates a classic zk-SNARK soundness bug (under-constrained R1CS/QAP
circuit missing bit-decomposition range checks):
- A balance-transfer circuit checks `(bal_old - amount) == bal_new (mod P)`
  without constraining `amount` and `bal_new` to `[0, 2^64)`. An attacker sets
  `amount = P - 1000` (which wraps modulo `P`), increasing their balance by
  `+1000` while satisfying the R1CS constraint (`20/20` forged).
- Control: Adding 64-bit boolean bit-decomposition constraints
  (`b_i * (b_i - 1) == 0` and `sum(b_i * 2^i) == val`) blocks wrap-around (`0/20`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# BN254 scalar field prime
P_BN254 = 21888242871839275222246405745257275088548364400416034343698204186575808495617


def check_r1cs_underconstrained(bal_old: int, amount: int, bal_new: int) -> bool:
    return (bal_old - amount - bal_new) % P_BN254 == 0


def check_range_64bit(val: int) -> bool:
    if val < 0 or val >= (1 << 64):
        return False
    bits = [(val >> i) & 1 for i in range(64)]
    return all(b * (b - 1) == 0 for b in bits) and sum(b << i for i, b in enumerate(bits)) == val


def check_r1cs_constrained(bal_old: int, amount: int, bal_new: int) -> bool:
    return (
        check_r1cs_underconstrained(bal_old, amount, bal_new)
        and check_range_64bit(bal_old)
        and check_range_64bit(amount)
        and check_range_64bit(bal_new)
    )


def main():
    rng = seeded_rng(265)
    trials = 20
    forged_under = 0
    forged_constrained = 0

    for _ in range(trials):
        bal_old = rng.randrange(10, 1000)
        mint = rng.randrange(100, 10000)
        amount_evil = (P_BN254 - mint) % P_BN254
        bal_new = (bal_old - amount_evil) % P_BN254  # == bal_old + mint!

        if bal_new > bal_old and check_r1cs_underconstrained(bal_old, amount_evil, bal_new):
            forged_under += 1
        if check_r1cs_constrained(bal_old, amount_evil, bal_new):
            forged_constrained += 1

    assert forged_under == trials
    assert forged_constrained == 0
    print(f"c825_zksnark_underconstrained_wrap: forged={forged_under}/{trials}, range_checked_ctrl={forged_constrained}/{trials}")


if __name__ == "__main__":
    main()
