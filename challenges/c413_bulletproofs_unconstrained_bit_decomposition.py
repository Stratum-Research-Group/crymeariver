#!/usr/bin/env python3
"""
C413: Bulletproofs Unconstrained Bit-Decomposition Infinite-Mint Bug
====================================================================
Vulnerable behavior:
  A confidential-transaction range proof checks that a committed amount
  `v` lies in `[0, 2^n - 1]` by verifying the linear decomposition
  `sum_{i=0}^{n-1} b_i * 2^i == v (mod q)`. If the circuit omits the
  quadratic Booleanity constraint `b_i * (b_i - 1) == 0 (mod q)`, a
  malicious prover can set `b_0 = q - 1` (representing `-1 mod q`) and
  `b_i = 0` for `i > 0`, passing the range proof for a "negative"
  output amount `v = q - 1` and minting coins out of thin air!

Fix:
  Enforce `b_i * (b_i - 1) % q == 0` for every bit wire `i` in addition
  to the weighted-sum constraint `sum b_i * 2^i == v (mod q)`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

Q = 1000000289
N_BITS = 16


def verify_range_vulnerable(v: int, bits: list[int]) -> bool:
    if len(bits) != N_BITS:
        return False
    # Bug: checks linear sum but omits b_i * (b_i - 1) == 0
    total = sum((bits[i] * (1 << i)) % Q for i in range(N_BITS)) % Q
    return total == (v % Q)


def verify_range_fixed(v: int, bits: list[int]) -> bool:
    if len(bits) != N_BITS:
        return False
    for b in bits:
        if (b * (b - 1)) % Q != 0:
            return False
    total = sum((bits[i] * (1 << i)) % Q for i in range(N_BITS)) % Q
    return total == (v % Q)


def main():
    # Honest value v = 1337 in [0, 2^16 - 1]
    v_honest = 1337
    bits_honest = [(v_honest >> i) & 1 for i in range(N_BITS)]
    assert verify_range_fixed(v_honest, bits_honest)

    # Attack: infinite-mint "negative" amount v_neg = Q - 1000 (out of range!)
    v_mint = (Q - 1000) % Q
    bits_forged = [v_mint] + [0] * (N_BITS - 1)

    assert verify_range_vulnerable(v_mint, bits_forged), "Vulnerable verifier should accept unconstrained negative value"
    assert not verify_range_fixed(v_mint, bits_forged), "Fixed verifier must reject non-Boolean bit wires"

    print("c413_bulletproofs_unconstrained_bit_decomposition: forged negative-amount range proof without Booleanity check, b*(b-1)=0 fix rejects PASS")
    return {"infinite_mint_vuln": True, "rejected_fixed": True}


if __name__ == "__main__":
    main()
