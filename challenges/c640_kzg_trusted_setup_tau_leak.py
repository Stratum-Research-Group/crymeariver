#!/usr/bin/env python3
"""
C640: KZG Trusted-Setup Leaked Toxic-Waste (tau) Opening Forgery vs MPC Ceremony Control.
Demonstrates across 5 seeds how retaining the powers-of-tau trapdoor tau lets an
attacker open a committed polynomial C = g^{f(tau)} to an arbitrary false value
y_false != f(z) at Fiat-Shamir point z while satisfying the KZG verification check,
contrasted with a 2-party multiplicative MPC ceremony (tau = tau_1 * tau_2) where
wiping tau_2 blocks forgery completely (0/5).
Seeds: [14, 28, 42, 56, 70].

Primitive : kzg trusted setup tau leak
Technique : C640: KZG Trusted-Setup Leaked Toxic-Waste (tau) Opening Forgery vs MPC Ceremony Control.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c640_kzg_trusted_setup_tau_leak.py
Control   : see negative-control assertion in main()
"""

import hashlib
import random

KIND = "attack"
SEEDS = (14, 28, 42, 56, 70)

# Verified 128-bit safe prime P = 2*Q + 1 (both P and Q prime)
P = 340282366920938463463374607431768223907
Q = 170141183460469231731687303715884111953
G = 4


def eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % Q
    return acc


def kzg_commit_srs(coeffs: list[int], srs: list[int]) -> int:
    acc = 1
    for c, g_tau_i in zip(coeffs, srs):
        acc = (acc * pow(g_tau_i, c, P)) % P
    return acc


class KZGVerifierOracle:
    """Holds only the ceremony's SRS2 trapdoor projection to simulate e(pi, [tau-z]_2) == e(C-[y]_1, [1]_2)."""

    def __init__(self, true_tau: int) -> None:
        self._tau = true_tau % Q
        self.srs = [pow(G, pow(self._tau, i, Q), P) for i in range(6)]

    def verify(self, commit: int, z: int, y: int, proof: int) -> bool:
        lhs = pow(proof, (self._tau - z) % Q, P)
        rhs = (commit * pow(pow(G, y % Q, P), -1, P)) % P
        return lhs == rhs


def main() -> None:
    leaked_forgeries = 0
    mpc_ceremony_ctrl = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        tau_1 = rng.randrange(2, Q - 1)
        tau_2 = rng.randrange(2, Q - 1)
        coeffs = [rng.randrange(1, Q - 1) for _ in range(4)]

        # Vulnerable single-party setup: toxic waste tau_1 is leaked/retained
        v_single = KZGVerifierOracle(tau_1)
        c_single = kzg_commit_srs(coeffs, v_single.srs)
        z = int.from_bytes(hashlib.sha256(f"kzg-chal-{seed}-{c_single}".encode()).digest(), "big") % Q
        y_true = eval_poly(coeffs, z)
        y_false = (y_true + 1337) % Q

        # Honest quotient proof opens y_true; leaked tau_1 forges proof for y_false!
        f_at_tau1 = eval_poly(coeffs, tau_1)
        pi_forged = pow(G, ((f_at_tau1 - y_false) * pow((tau_1 - z) % Q, -1, Q)) % Q, P)
        if v_single.verify(c_single, z, y_false, pi_forged):
            leaked_forgeries += 1

        # Negative control: 2-party MPC ceremony tau = tau_1 * tau_2 mod Q where tau_2 is destroyed
        tau_mpc = (tau_1 * tau_2) % Q
        v_mpc = KZGVerifierOracle(tau_mpc)
        c_mpc = kzg_commit_srs(coeffs, v_mpc.srs)
        y_mpc_true = eval_poly(coeffs, z)
        # Honest polynomial quotient q(X) = (f(X) - f(z)) / (X - z) works using SRS alone (without knowing tau_mpc)
        # Attacker knowing ONLY tau_1 attempts to forge y_false on c_mpc:
        f_guess = eval_poly(coeffs, tau_1)
        pi_bad = pow(G, ((f_guess - y_false) * pow((tau_1 - z) % Q, -1, Q)) % Q, P)
        if v_mpc.verify(c_mpc, z, y_false, pi_bad):
            mpc_ceremony_ctrl += 1
        assert y_mpc_true == y_true

    assert leaked_forgeries == len(SEEDS), f"Expected 5/5 KZG openings forged with leaked tau, got {leaked_forgeries}"
    assert mpc_ceremony_ctrl == 0, f"Expected 0/5 forgeries under 2-party MPC ceremony, got {mpc_ceremony_ctrl}"
    print(f"C640 KZG Toxic-Waste Forgery: leaked_tau_forged={leaked_forgeries}/5, mpc_ceremony_ctrl={mpc_ceremony_ctrl}/5 PASS")


if __name__ == "__main__":
    main()
