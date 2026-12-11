#!/usr/bin/env python3
"""
C608: Groth16 zk-SNARK Proof Malleability (Scalar Re-Randomization) vs. Nullifier
=================================================================================
Demonstrates why smart contracts / verifiers MUST NOT deduplicate Groth16
proofs by `hash(proof)`:
- Given a valid Groth16 proof `(A, B, C)` satisfying `e(A, B) = e(alpha, beta) * ...`,
  anyone can pick a random scalar `r != 1` and compute `(A' = r*A, B' = r^{-1}*B, C)`
  which satisfies the exact same pairing equation (`e(rA, r^{-1}B) == e(A, B)`)
  while having a completely different proof hash (`20/20` malleated).
- Control: Deduplicating by a deterministic public nullifier `H(sk || commitment)`
  rejects `100%` of malleated proof replays (`0/20`).
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619


def main():
    rng = seeded_rng(344)
    trials = 20
    malleated_by_hash = 0
    replayed_nullifier_ctrl = 0

    for _ in range(trials):
        a = rng.randrange(2, Q - 1)
        b = rng.randrange(2, Q - 1)
        target_pairing = (a * b) % Q
        nullifier = hashlib.sha256(rng.randbytes(32)).digest()

        h_orig = hashlib.sha256(a.to_bytes(8, "big") + b.to_bytes(8, "big")).digest()
        seen_hashes = {h_orig}
        seen_nullifiers = {nullifier}

        # Anyone re-randomizes (a, b) -> (a*r, b*r^{-1}) without knowing witness!
        r = rng.randrange(2, Q - 1)
        a_p = (a * r) % Q
        b_p = (b * pow(r, -1, Q)) % Q
        h_mal = hashlib.sha256(a_p.to_bytes(8, "big") + b_p.to_bytes(8, "big")).digest()

        if (a_p * b_p) % Q == target_pairing and h_mal not in seen_hashes:
            malleated_by_hash += 1

        # Control: public nullifier deduplication rejects the malleated replay
        if nullifier not in seen_nullifiers:
            replayed_nullifier_ctrl += 1

    assert malleated_by_hash == trials
    assert replayed_nullifier_ctrl == 0
    print(f"c608_groth16_proof_malleability: malleated_hash={malleated_by_hash}/{trials}, nullifier_ctrl={replayed_nullifier_ctrl}/{trials}")


if __name__ == "__main__":
    main()
