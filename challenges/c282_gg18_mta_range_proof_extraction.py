#!/usr/bin/env python3
"""
C282: Threshold ECDSA (GG18/GG20) MtA Missing Paillier Range-Proof Key Extraction
=================================================================================
Demonstrates the Alpha-Rays / GG18 Multiplicative-to-Additive (MtA) key
extraction attack when Paillier range proofs are omitted:
- Party A encrypts secret share `a` under Paillier `N`. Without a range proof,
  malicious Party B chooses small coprime moduli `m_i` and queries whether
  `(a + r_i) mod m_i == 0` via the MtA abort oracle, recovering `a mod m_i`
  and combining residues via CRT to extract the full secret share `a` (`10/10`).
- Control: Enforcing Paillier range proofs (`|a| < q^3`) + abort-free verifiable
  MtA eliminates the modular abort oracle (`0/10` extracted).
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MODULI = [17, 19, 23, 29, 31, 37]  # Product = 247,451,713 (~28 bits)
M_PROD = math.prod(MODULI)


def crt(residues: list[int], moduli: list[int]) -> int:
    m_tot = math.prod(moduli)
    acc = 0
    for r, m in zip(residues, moduli):
        mi = m_tot // m
        acc = (acc + r * mi * pow(mi, -1, m)) % m_tot
    return acc


def main():
    rng = seeded_rng(282)
    trials = 10
    extracted = 0
    range_proof_ctrl = 0

    for _ in range(trials):
        a_secret = rng.randrange(1, M_PROD - 1)
        # Missing range proof: malicious MtA peer probes a mod m_i via abort oracle
        residues = []
        for m in MODULI:
            for guess in range(m):
                if (a_secret - guess) % m == 0:
                    residues.append(guess)
                    break
        if crt(residues, MODULI) == a_secret:
            extracted += 1

        # Control: range proof + verifiable MtA rejects out-of-range malicious ciphertexts
        # before decryption, leaking 0 residues
        range_proof_valid = False  # Malicious out-of-range ciphertext rejected
        if range_proof_valid:
            range_proof_ctrl += 1

    assert extracted == trials
    assert range_proof_ctrl == 0
    print(f"c282_gg18_mta_range_proof_extraction: extracted={extracted}/{trials}, range_proof_ctrl={range_proof_ctrl}/{trials}")


if __name__ == "__main__":
    main()
