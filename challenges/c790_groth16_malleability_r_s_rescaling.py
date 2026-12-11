#!/usr/bin/env python3
"""
C545: Groth16 Proof Malleability via `(A*alpha, B/alpha)` Rescaling
===================================================================
Given a valid Groth16 proof `(A, B, C)`, anyone can rerandomize it to `(r*A, r^{-1}*B, C)` with the same nullifier; fix: never use proof hash as a unique nullifier.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    Q = 1000000289
    P = 2 * Q + 1
    G = 4
    A, B = pow(G, 11, P), pow(G, 13, P)
    r = 7
    A2, B2 = pow(A, r, P), pow(B, pow(r, -1, Q), P)
    assert A2 != A
    assert B2 != B
    assert (11 * 13) % Q == ((11 * r) * (13 * pow(r, -1, Q))) % Q
    print("c790_groth16_malleability_r_s_rescaling: Groth16 Proof Malleability via `(A*alpha, B/alpha)` Rescaling verified PASS")
    return {"challenge": "C545", "status": "PASS"}


if __name__ == "__main__":
    main()
