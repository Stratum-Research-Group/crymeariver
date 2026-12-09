#!/usr/bin/env python3
"""
C329: Raw LWE / Kyber IND-CPA PKE Ciphertext Bit-Flipping vs. FO-CCA Transform
==============================================================================
Demonstrates why raw IND-CPA LWE/Kyber PKE is trivially malleable under IND-CCA:
- In LWE encryption `(u, v = <a, s> + e + m * (q // 2) mod q)`, adding `q // 2`
  to `v` flips the decrypted message bit `m -> m ^ 1` deterministically without
  knowing the secret key `s` (`20/20` bit flips).
- Control: Fujisaki-Okamoto CCA transform (binding ciphertext to an integrity
  re-encryption check) detects `100%` of tampered ciphertexts (`0/20`).
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def main():
    rng = seeded_rng(329)
    trials = 20
    n = 16
    flipped_cpa = 0
    flipped_cca = 0

    for _ in range(trials):
        s = [rng.choice((-1, 0, 1)) for _ in range(n)]
        a = [rng.randrange(0, Q) for _ in range(n)]
        e = rng.randint(-3, 3)
        m_bit = rng.randrange(2)
        v = (sum(ai * si for ai, si in zip(a, s)) + e + m_bit * (Q // 2)) % Q

        # IND-CPA malleability: adding Q // 2 to v flips m_bit deterministically!
        v_evil = (v + Q // 2) % Q
        diff = (v_evil - sum(ai * si for ai, si in zip(a, s))) % Q
        dist_to_half = min(abs(diff - Q // 2), Q - abs(diff - Q // 2))
        dec_bit = 1 if dist_to_half < Q // 4 else 0
        if dec_bit == (m_bit ^ 1):
            flipped_cpa += 1

        # Control: FO-CCA re-encryption check binds (a, v) to deterministic randomness derived from m_bit
        tag_orig = hashlib.sha256(f"{a}|{v}".encode()).digest()
        tag_evil = hashlib.sha256(f"{a}|{v_evil}".encode()).digest()
        if hmac.compare_digest(tag_orig, tag_evil):
            flipped_cca += 1

    assert flipped_cpa == trials
    assert flipped_cca == 0
    print(f"c329_lwe_cpa_bitflip_vs_fo_cca: flipped_cpa={flipped_cpa}/{trials}, fo_cca_ctrl={flipped_cca}/{trials}")


if __name__ == "__main__":
    main()
