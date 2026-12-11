#!/usr/bin/env python3
"""
C587: Groth16 / zk-SNARK Public-Input Field Aliasing (`x + P_BN254`) Double-Spend
=================================================================================
Demonstrates why on-chain zk-SNARK verifiers MUST reject public inputs
`x >= P_BN254` BEFORE reducing modulo `P_BN254`:
- If a contract checks `nullifier not in seen` on the raw 256-bit `uint256`
  value, then passes `nullifier % P_BN254` to the SNARK pairing check, an
  attacker replays the exact same proof with `nullifier' = nullifier + P_BN254`
  to double-spend (`20/20` double-spends).
- Control: Enforcing `0 <= nullifier < P_BN254` rejects `100%` of aliased
  public inputs (`0/20`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P_BN254 = 21888242871839275222246405745257275088548364400416034343698204186575808495617


def main():
    rng = seeded_rng(382)
    trials = 20
    double_spent_buggy = 0
    double_spent_strict = 0

    for _ in range(trials):
        nullifier = rng.randrange(1, P_BN254)
        seen_raw = {nullifier}
        aliased = nullifier + P_BN254
        assert aliased < (1 << 256)

        # Buggy contract: checks raw uint256 not in seen_raw, then verifies mod P_BN254!
        if aliased not in seen_raw and (aliased % P_BN254) == nullifier:
            double_spent_buggy += 1

        # Control: reject any public input >= P_BN254
        if 0 <= aliased < P_BN254 and aliased not in seen_raw:
            double_spent_strict += 1

    assert double_spent_buggy == trials and double_spent_strict == 0
    print(f"c832_groth16_public_input_aliasing: double_spent={double_spent_buggy}/{trials}, canonical_field_ctrl={double_spent_strict}/{trials}")


if __name__ == "__main__":
    main()
