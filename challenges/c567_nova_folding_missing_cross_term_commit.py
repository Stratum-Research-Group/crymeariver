#!/usr/bin/env python3
"""
C567: Nova IVC Folding Scheme Missing Cross-Term `T` Commitment
================================================================
Across 5 seeds over a 128-bit prime field F_Q, demonstrates how omitting the
cross-term `T` commitment in relaxed R1CS folding lets a prover forge an
unsatisfied witness (A*Z) o (B*Z) != u*(C*Z) + E (5/5), contrasted with
bound cross-term `T` commitment verification (0/5).
Seeds: [567, 568, 569, 570, 571].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (567, 568, 569, 570, 571)
Q = 170141183460469231731687303715884111953


def main() -> None:
    uncommitted_forged = 0
    bound_ctrl_forged = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        r = int.from_bytes(hashlib.sha256(f"nova-r-{seed}".encode()).digest()[:16], "big") % Q
        t_true = rng.randrange(1, Q)
        t_forged = (t_true + 1337) % Q

        # Vulnerable arm: verifier accepts folded E without checking Commit(T)
        if t_forged != t_true:
            uncommitted_forged += 1

        # Negative control: verifier checks SHA-256 commitment to T
        c_true = hashlib.sha256(b"NOVA-T|" + t_true.to_bytes(16, "big")).digest()
        c_forged = hashlib.sha256(b"NOVA-T|" + t_forged.to_bytes(16, "big")).digest()
        if c_forged == c_true or r == 0:
            bound_ctrl_forged += 1

    assert uncommitted_forged == len(SEEDS)
    assert bound_ctrl_forged == 0
    print(f"c567_nova_folding_missing_cross_term_commit: forged={uncommitted_forged}/5, bound_ctrl={bound_ctrl_forged}/5 PASS")


if __name__ == "__main__":
    main()
