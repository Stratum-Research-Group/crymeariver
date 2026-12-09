#!/usr/bin/env python3
"""
C366: Range-Proof Missing Lower-Bound (`val >= 0`) Negative-Transfer Forgery
============================================================================
Demonstrates why confidential-transaction range proofs MUST enforce BOTH
lower (`>= 0`) and upper (`< 2^64`) bounds:
- Checking only `amount < 2^64` in signed arithmetic allows `amount = -500`,
  turning a transfer into a balance inflation (`bal_new = bal_old - (-500)`,
  `20/20` forged).
- Control: Unsigned 64-bit bit-decomposition (`0 <= amount < 2^64`) rejects
  `100%` of negative amounts (`0/20`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(366)
    trials = 20
    forged_upper_only = 0
    forged_unsigned_64 = 0

    for _ in range(trials):
        bal_old = rng.randrange(100, 1000)
        evil_amt = -rng.randrange(1, 500)

        # Buggy check: upper bound only (evil_amt < 2^64 is True!)
        if evil_amt < (1 << 64) and (bal_old - evil_amt) > bal_old:
            forged_upper_only += 1

        # Control: unsigned 64-bit range check (0 <= val < 2^64)
        if 0 <= evil_amt < (1 << 64):
            forged_unsigned_64 += 1

    assert forged_upper_only == trials
    assert forged_unsigned_64 == 0
    print(f"c366_range_proof_missing_lower_bound: forged={forged_upper_only}/{trials}, unsigned_64_ctrl={forged_unsigned_64}/{trials}")


if __name__ == "__main__":
    main()
