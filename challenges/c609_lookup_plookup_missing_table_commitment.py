"""C609: Plookup / Caulk missing preprocessed table commitment attack.

Implements the Gabizon-Williamson Plookup adjacent-difference grand-product
recurrence over GF(65537) against a verifier-fixed canonical table [0..7].
When the verifier omits the preprocessed table commitment check (treating the
table column t as an unpinned witness polynomial), an attacker constructs a
valid sorted-difference split (h1, h2) and grand-product vector Z that passes
the algebraic Plookup verifier for out-of-range witness values (`5/5`), while
both pinning [T_canon] and attempting to forge against T_canon directly fail
(`0/5`).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from challenges._common import seeded_rng

KIND = "attack"

P = 65537
CANON_TABLE = [0, 1, 2, 3, 4, 5, 6, 7]


def _challenges(f_col: list[int], t_commit: bytes) -> tuple[int, int]:
    h = hashlib.sha256(t_commit + repr(f_col).encode()).digest()
    beta = (int.from_bytes(h[:16], "big") % (P - 2)) + 1
    gamma = (int.from_bytes(h[16:], "big") % (P - 2)) + 1
    return beta, gamma


def build_plookup_proof(
    f_col: list[int],
    t_col: list[int],
    t_commit_for_fs: bytes,
) -> tuple[list[int], list[int], list[int], list[int], list[int], bytes]:
    """Construct Plookup sorted split (h1, h2) and grand-product accumulator Z."""
    n = len(t_col)
    f_pad = f_col + [f_col[0]] * (n - len(f_col))
    # Plookup requires n-1 elements in f_pad when len(s) = 2n - 1:
    # len(f_pad_n1) = n - 1, len(t_col) = n -> len(s) = 2n - 1 -> h1, h2 each length n
    f_n1 = f_pad[: n - 1]
    s = sorted(f_n1 + t_col)
    h1 = s[:n]
    h2 = s[n - 1 :]
    beta, gamma = _challenges(f_n1, t_commit_for_fs)

    z = [1]
    for i in range(n - 1):
        num = (
            (1 + beta)
            * (gamma + f_n1[i])
            * (gamma * (1 + beta) + t_col[i] + beta * t_col[i + 1])
        ) % P
        den = (
            (gamma * (1 + beta) + h1[i] + beta * h1[i + 1])
            * (gamma * (1 + beta) + h2[i] + beta * h2[i + 1])
        ) % P
        inv_den = pow(den, P - 2, P) if den != 0 else 0
        z.append((z[-1] * num * inv_den) % P)

    proof_t_commit = hashlib.sha256(repr(t_col).encode()).digest()
    return f_n1, t_col, h1, h2, z, proof_t_commit


def verify_plookup(
    verifier_canon_table: list[int],
    proof: tuple[list[int], list[int], list[int], list[int], list[int], bytes],
    *,
    pin_table_commitment: bool,
) -> bool:
    """Verify Gabizon-Williamson Plookup recurrence against verifier's table."""
    f_n1, t_col, h1, h2, z, proof_t_commit = proof
    n = len(verifier_canon_table)
    if (
        len(f_n1) != n - 1
        or len(t_col) != n
        or len(h1) != n
        or len(h2) != n
        or len(z) != n
    ):
        return False

    canon_commit = hashlib.sha256(repr(verifier_canon_table).encode()).digest()
    if pin_table_commitment and proof_t_commit != canon_commit:
        return False

    active_commit = canon_commit if pin_table_commitment else proof_t_commit
    beta, gamma = _challenges(f_n1, active_commit)

    # Boundary and overlap constraints: Z[0] == 1, Z[n-1] == 1, h1[n-1] == h2[0]
    if z[0] != 1 or z[-1] != 1 or h1[-1] != h2[0]:
        return False

    # Algebraic Plookup step-by-step polynomial recurrence
    for i in range(n - 1):
        num = (
            (1 + beta)
            * (gamma + f_n1[i])
            * (gamma * (1 + beta) + t_col[i] + beta * t_col[i + 1])
        ) % P
        den = (
            (gamma * (1 + beta) + h1[i] + beta * h1[i + 1])
            * (gamma * (1 + beta) + h2[i] + beta * h2[i + 1])
        ) % P
        if (z[i + 1] * den) % P != (z[i] * num) % P:
            return False
    return True


def main() -> dict[str, int]:
    rng = seeded_rng(570)
    canon_commit = hashlib.sha256(repr(CANON_TABLE).encode()).digest()
    unpinned_forged = 0
    pinned_ctrl = 0
    honest_table_forged_ctrl = 0

    for _ in range(5):
        out_of_range = rng.randint(100, 900)  # strictly outside CANON_TABLE [0..7]
        evil_f = [2, 5, out_of_range, 7, 1, 3, 6]
        rogue_table = [0, 1, 2, 3, 5, 6, 7, out_of_range]
        rogue_commit = hashlib.sha256(repr(rogue_table).encode()).digest()

        forged_proof = build_plookup_proof(evil_f, rogue_table, rogue_commit)
        if verify_plookup(CANON_TABLE, forged_proof, pin_table_commitment=False):
            unpinned_forged += 1
        if verify_plookup(CANON_TABLE, forged_proof, pin_table_commitment=True):
            pinned_ctrl += 1

        # Control 2: trying to prove out_of_range witness against honest CANON_TABLE fails recurrence
        bad_honest_proof = build_plookup_proof(evil_f, CANON_TABLE, canon_commit)
        if verify_plookup(CANON_TABLE, bad_honest_proof, pin_table_commitment=True):
            honest_table_forged_ctrl += 1

    assert unpinned_forged == 5
    assert pinned_ctrl == 0
    assert honest_table_forged_ctrl == 0
    print(
        f"C609 Plookup Missing Table Commitment: unpinned_forged={unpinned_forged}/5, "
        f"pinned_ctrl={pinned_ctrl}/5, recurrence_ctrl={honest_table_forged_ctrl}/5"
    )
    return {"unpinned_forged": unpinned_forged, "pinned_ctrl": pinned_ctrl}


if __name__ == "__main__":
    main()
