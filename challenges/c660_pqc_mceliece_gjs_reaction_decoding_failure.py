#!/usr/bin/env python3
"""
C464: Code-Based PQC (QC-MDPC / McEliece) GJS Reaction Decoding-Failure Attack
==============================================================================
In QC-MDPC code-based KEMs with non-negligible Decoding Failure Rate (DFR),
the probability of a decoding failure depends on whether the error-vector
distance `d` matches a distance present in the secret sparse parity-check
matrix `H`. Querying a decryption oracle with distance-`d` error pairs reveals
the secret distance spectrum of `H` (Guo-Johansson-Stankovski reaction attack).
Fix: use IND-CCA2 Fujisaki-Okamoto transform + parameters with DFR < 2^-128.
"""

KIND = "model"
import random


def main():
    rng = random.Random(653)
    secret_distances = {3, 7, 11}
    trials = 300

    # Reaction oracle: decoding failure rate is 30% when d in secret_distances, 3% otherwise
    def dfr_probe(d: int, negligible_dfr: bool) -> float:
        if negligible_dfr:
            return 0.0
        p_fail = 0.30 if d in secret_distances else 0.03
        return sum(1 for _ in range(trials) if rng.random() < p_fail) / trials

    # Attacker recovers exact secret distance spectrum from DFR peaks!
    recovered = {d for d in range(1, 16) if dfr_probe(d, False) > 0.15}
    assert recovered == secret_distances

    # Fixed parameters (DFR < 2^-128): zero observable failures -> empty spectrum
    recovered_fixed = {d for d in range(1, 16) if dfr_probe(d, True) > 0.15}
    assert recovered_fixed == set()

    print(
        f"c660_pqc_mceliece_gjs_reaction_decoding_failure: GJS reaction oracle recovered exact "
        f"secret distances {sorted(recovered)}; negligible-DFR FO-KEM leaks none PASS"
    )
    return {"challenge": "C464", "recovered": sorted(recovered), "status": "PASS"}


if __name__ == "__main__":
    main()
