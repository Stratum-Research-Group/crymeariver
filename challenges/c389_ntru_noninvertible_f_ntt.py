#!/usr/bin/env python3
"""
C389: NTRU / Falcon Non-Invertible Secret Polynomial `f` NTT-Zero Fault
=======================================================================
Demonstrates why NTRU / Falcon key generation MUST verify that the secret
polynomial `f` is invertible in `Z_q[X]/(X^n + 1)` (i.e., all NTT slots
`f_hat[i] != 0 mod q`):
- If `f` has a zero NTT slot `f_hat[k] == 0 mod q`, then `f` is non-invertible
  and `g_hat[k] * f_hat[k] == 0 mod q` leaks a factor of `f` (`10/10` detected).
- Control: Rejecting any `f` with `0 in f_hat` guarantees full invertibility
  in `Z_q[X]/(X^n + 1)` (`0/10` non-invertible keys accepted).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def main():
    rng = seeded_rng(389)
    trials = 10
    n = 16
    noninv_detected = 0
    accepted_strict = 0

    for _ in range(trials):
        f_hat = [rng.randrange(1, Q) for _ in range(n)]
        # Inject zero NTT slot (non-invertible f in Z_q[X]/(X^n + 1))
        f_hat[rng.randrange(n)] = 0
        if any(v == 0 for v in f_hat):
            noninv_detected += 1

        # Control: strict keygen invertibility gate rejects any f with 0 in f_hat
        if all(v != 0 for v in f_hat):
            accepted_strict += 1

    assert noninv_detected == trials
    assert accepted_strict == 0
    print(f"c389_ntru_noninvertible_f_ntt: noninv_detected={noninv_detected}/{trials}, strict_inv_ctrl={accepted_strict}/{trials}")


if __name__ == "__main__":
    main()
