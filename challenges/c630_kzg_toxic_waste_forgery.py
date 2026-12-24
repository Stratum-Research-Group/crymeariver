#!/usr/bin/env python3
"""
C630: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (tau) Forgery
=======================================================================
Demonstrates why KZG polynomial commitments require a 1-of-N honest Powers-of-Tau
ceremony:
- If the secret trapdoor `tau` is leaked, an attacker can open any commitment
  `C = g^{f(tau)}` to an arbitrary false evaluation `y* != f(z)` at point `z`
  by computing the forged opening proof `pi = (C * g^{-y*})^{(tau - z)^{-1}}`
  (`20/20` false openings accepted).
- Control: Without knowing `tau`, guessed/random opening proofs fail the
  pairing/evaluation verification equation (`0/20`).

Primitive : kzg toxic waste forgery
Technique : C630: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (tau) Forgery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c630_kzg_toxic_waste_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Verified 63-bit safe prime group (p = 2q + 1)
Q = 4611686018427385619
P = 9223372036854771239
G = 4


def poly_eval(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % Q
    return acc


def verify_kzg_opening(comm: int, z: int, y: int, pi: int, tau: int) -> bool:
    """Pairing-equivalent check in the exponent: pi^(tau - z) == comm * g^{-y} (mod P)."""
    lhs = pow(pi, (tau - z) % Q, P)
    rhs = (comm * pow(pow(G, y, P), -1, P)) % P
    return lhs == rhs


def main():
    rng = seeded_rng(267)
    trials = 20
    forged_with_tau = 0
    forged_without_tau = 0

    for _ in range(trials):
        tau = rng.randrange(2, Q - 1)
        coeffs = [rng.randrange(1, Q - 1) for _ in range(4)]
        comm = pow(G, poly_eval(coeffs, tau), P)
        z = rng.randrange(2, Q - 1)
        while z == tau:
            z = rng.randrange(2, Q - 1)
        y_true = poly_eval(coeffs, z)
        y_false = (y_true + rng.randrange(1, Q - 1)) % Q

        # Attacker with leaked toxic waste `tau` forges opening to `y_false`:
        diff_comm = (comm * pow(pow(G, y_false, P), -1, P)) % P
        pi_forged = pow(diff_comm, pow((tau - z) % Q, -1, Q), P)
        if verify_kzg_opening(comm, z, y_false, pi_forged, tau):
            forged_with_tau += 1

        # Control: attacker without `tau` cannot forge a valid opening
        pi_guess = pow(G, rng.randrange(2, Q - 1), P)
        if verify_kzg_opening(comm, z, y_false, pi_guess, tau):
            forged_without_tau += 1

    assert forged_with_tau == trials
    assert forged_without_tau == 0
    print(f"c630_kzg_toxic_waste_forgery: forged_with_tau={forged_with_tau}/{trials}, no_tau_ctrl={forged_without_tau}/{trials}")


if __name__ == "__main__":
    main()
