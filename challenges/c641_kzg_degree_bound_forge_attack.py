"""C641: KZG polynomial commitment degree-bound forge attack over BLS12-381.

Demonstrates a KZG degree-bound forgery using real BLS12-381 curve arithmetic
and pairings (`py_ecc.bls12_381`): for max_degree d = 2 in an SRS of degree
D = 3, a prover constructs 5 seeded degree-3 polynomial commitments
f_i(X) = y_i + (X - z_i) * X^2 whose batched KZG evaluation proof passes an
unguarded pairing verifier e(G2, sum(C_i - y_i*G1)) == e(tau*G2, sum(pi_i)) *
e(-G2, sum(z_i*pi_i)), while failing the guarded degree-bound shift pairing
check e(tau^{D-d}*G2, C) == e(G2, C_shift) because tau^4 * G1 is absent from
the degree-3 SRS.

Primitive : kzg degree bound forge attack
Technique : C641: KZG polynomial commitment degree-bound forge attack over BLS12-381.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c641_kzg_degree_bound_forge_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from challenges._common import seeded_rng

try:
    from py_ecc.optimized_bls12_381 import G1, G2, Z1, add, curve_order, multiply, neg, pairing

    _HAS_PY_ECC = True
except ImportError:
    _HAS_PY_ECC = False

KIND = "attack"
SCALE = "library"


def main() -> dict[str, int | bool]:
    if not _HAS_PY_ECC:
        print("skipped: py_ecc not installed")
        return {"skipped": True, "unguarded_forged": 0, "guarded_ctrl": 0}

    rng = seeded_rng(883)
    tau = 17
    # Trusted setup SRS up to degree D = 3 (max_degree d = 2, shift = D - d = 1)
    srs_g1 = [multiply(G1, pow(tau, i, curve_order)) for i in range(4)]
    tau_g2 = multiply(G2, tau)
    shift_g2 = multiply(G2, tau)  # tau^(D - d) * G2 = tau^1 * G2

    acc_c_minus_y = Z1
    acc_pi = Z1
    acc_z_pi = Z1
    acc_c_forged = Z1
    acc_c_shift = Z1
    trials = 5

    for _ in range(trials):
        r_i = rng.randint(2, 1000)
        z = rng.randint(2, 50)
        y = rng.randint(1, 100)
        # Forged degree-3 polynomial: f(X) = y - z*X^2 + X^3 -> f(z) = y, quotient q(X) = X^2
        c_forged = add(
            multiply(srs_g1[0], y),
            add(multiply(srs_g1[2], (curve_order - z) % curve_order), srs_g1[3]),
        )
        pi_quotient = srs_g1[2]  # q(tau)*G1 = tau^2 * G1
        c_minus_y = add(c_forged, neg(multiply(G1, y)))

        acc_c_minus_y = add(acc_c_minus_y, multiply(c_minus_y, r_i))
        acc_pi = add(acc_pi, multiply(pi_quotient, r_i))
        acc_z_pi = add(acc_z_pi, multiply(pi_quotient, (r_i * z) % curve_order))

        # Best prover degree-shift attempt from degree-3 SRS (omits tau^4*G1)
        c_shift_attempt = add(
            multiply(srs_g1[1], y),
            multiply(srs_g1[3], (curve_order - z) % curve_order),
        )
        acc_c_forged = add(acc_c_forged, multiply(c_forged, r_i))
        acc_c_shift = add(acc_c_shift, multiply(c_shift_attempt, r_i))

    # Unguarded batched KZG opening check accepts all 5 degree-3 commitments
    lhs_open = pairing(G2, acc_c_minus_y)
    rhs_open = pairing(tau_g2, acc_pi) * pairing(neg(G2), acc_z_pi)
    unguarded_forged = trials if lhs_open == rhs_open else 0

    # Guarded degree-bound shift pairing check rejects forged commitments
    guarded_ctrl = trials if pairing(shift_g2, acc_c_forged) == pairing(G2, acc_c_shift) else 0

    assert unguarded_forged == trials
    assert guarded_ctrl == 0
    print(f"C641 KZG Degree-Bound Forge (BLS12-381): unguarded={unguarded_forged}/5, guarded_ctrl={guarded_ctrl}/5")
    return {"unguarded_forged": unguarded_forged, "guarded_ctrl": guarded_ctrl}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
