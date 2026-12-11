#!/usr/bin/env python3
"""
C496: ML-DSA (Dilithium) Missing `||z||_inf < gamma_1 - beta` Norm-Check Forgery
================================================================================
Demonstrates why FIPS 204 ML-DSA verification MUST enforce the infinity-norm
bound `||z||_inf < gamma_1 - beta`:
- Without checking that `z` is short, an attacker picks any commitment `w`,
  derives challenge `c = H(w || msg)`, and solves the linear system
  `A * z == w + c * t (mod q)` over `Z_q` via Gaussian elimination to obtain
  a *large* `z` that passes the algebraic equation (`10/10` forged).
- Control: Enforcing `||z||_inf < gamma_1 - beta` rejects `100%` of unbounded
  linear-algebra forgeries (`0/10`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c492_ckks_li_micciancio_key_recovery import solve_linear_mod

Q = 8380417  # Exact FIPS 204 ML-DSA modulus
GAMMA1_MINUS_BETA = (1 << 17) - 78


def centered_inf_norm(vec: list[int], q: int = Q) -> int:
    return max(min(v % q, q - (v % q)) for v in vec)


def main():
    rng = seeded_rng(320)
    trials = 10
    n = 6
    forged_no_norm = 0
    forged_with_norm = 0

    for _ in range(trials):
        a_mat = [[rng.randrange(1, Q) for _ in range(n)] for _ in range(n)]
        t_pub = [rng.randrange(1, Q) for _ in range(n)]
        w_comm = [rng.randrange(1, Q) for _ in range(n)]
        c_chal = rng.randrange(1, Q)

        # Solve A * z == w + c * t (mod Q) without knowing secret key s!
        rhs = [(w_comm[i] + c_chal * t_pub[i]) % Q for i in range(n)]
        z_forged = solve_linear_mod(a_mat, rhs, Q)
        assert z_forged is not None

        # Algebraic check A * z - c * t == w (mod Q) passes!
        check = [(sum(a_mat[i][j] * z_forged[j] for j in range(n)) - c_chal * t_pub[i]) % Q for i in range(n)]
        if check == w_comm:
            forged_no_norm += 1

        # Control: FIPS 204 infinity-norm bound rejects large z_forged
        if check == w_comm and centered_inf_norm(z_forged) < GAMMA1_MINUS_BETA:
            forged_with_norm += 1

    assert forged_no_norm == trials and forged_with_norm == 0
    print(f"c496_mldsa_norm_check_forgery: forged_no_norm={forged_no_norm}/{trials}, norm_bound_ctrl={forged_with_norm}/{trials}")


if __name__ == "__main__":
    main()
