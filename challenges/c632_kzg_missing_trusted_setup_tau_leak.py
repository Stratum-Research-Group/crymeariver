#!/usr/bin/env python3
"""
C632: KZG Polynomial Commitment Toxic-Waste Tau Trapdoor Forgery
================================================================
Vulnerable behavior:
  A KZG polynomial commitment commits to `f(X)` as `C = g^{f(tau)}` using
  a structured reference string (SRS) `{ g^{tau^i} }`. Opening `f(z) = y`
  requires a witness `pi = g^{q(tau)}` where `q(X) = (f(X) - y) / (X - z)`,
  checked via pairing `e(C / g^y, g) == e(pi, g^{tau - z})`.
  If the trusted-setup toxic waste `tau` is leaked (or predictable), an
  adversary can open ANY commitment `C` to ANY arbitrary fake evaluation
  `y_fake != f(z)` at `z` by computing `pi_fake = (C * g^{-y_fake})^{(tau - z)^{-1}}`.

Fix:
  Generate the SRS via a multi-party Powers-of-Tau ceremony where each
  participant mixes fresh CSPRNG entropy `tau_i` so `tau = prod(tau_i)`
  is unknown to any strict subset of participants (1-of-N honesty).

Primitive : kzg missing trusted setup tau leak
Technique : C632: KZG Polynomial Commitment Toxic-Waste Tau Trapdoor Forgery
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c632_kzg_missing_trusted_setup_tau_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "toy"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % Q
    return acc


def kzg_verify(C: int, z: int, y: int, pi: int, tau_secret: int) -> bool:
    # Pairing check e(C * g^{-y}, g) == e(pi, g^{tau - z})
    lhs = (C * pow(G, (-y) % Q, P)) % P
    rhs = pow(pi, (tau_secret - z) % Q, P)
    return lhs == rhs


def main():
    rng = seeded_rng(427)
    # Honest polynomial f(X) = 5 + 3X + 7X^2
    coeffs = [5, 3, 7]
    z = 11
    y_true = eval_poly(coeffs, z)

    # Vulnerable: toxic waste tau leaked to attacker
    tau_leaked = rng.randrange(2, Q)
    C = pow(G, eval_poly(coeffs, tau_leaked), P)

    # Attack: open C to a completely fake evaluation y_fake != y_true
    y_fake = (y_true + 99999) % Q
    assert y_fake != y_true
    inv_tz = pow((tau_leaked - z) % Q, -1, Q)
    pi_fake = pow((C * pow(G, (-y_fake) % Q, P)) % P, inv_tz, P)
    assert kzg_verify(C, z, y_fake, pi_fake, tau_leaked), "Toxic-waste tau must allow arbitrary fake opening"

    # Fix: 2-party MPC Powers-of-Tau where honest party 2 contributes secret tau_2
    # Attacker only knows tau_1; actual tau = (tau_1 * tau_2) mod Q
    tau_1 = rng.randrange(2, Q)
    tau_2_honest = rng.randrange(2, Q)
    tau_mpc = (tau_1 * tau_2_honest) % Q
    C_mpc = pow(G, eval_poly(coeffs, tau_mpc), P)

    # Attacker tries to forge using only tau_1 -> fails verification against tau_mpc
    pi_attempt = pow((C_mpc * pow(G, (-y_fake) % Q, P)) % P, pow((tau_1 - z) % Q, -1, Q), P)
    assert not kzg_verify(C_mpc, z, y_fake, pi_attempt, tau_mpc)

    print("c632_kzg_missing_trusted_setup_tau_leak: leaked tau forged fake KZG opening, 2-party MPC Powers-of-Tau fix rejects PASS")
    return {"tau_forged": True, "mpc_blocked": True}


if __name__ == "__main__":
    main()
