#!/usr/bin/env python3
"""
C588: Schnorr / EdDSA Batch-Verification Rogue Cancellation (Missing Random Weights)
====================================================================================
Demonstrates why batch signature verification MUST multiply each signature by
an independent random scalar `z_i`:
- Without random weights, a naive batch verifier checks
  `g^{s_1 + s_2} == R_1 * R_2 * pk_1^{c_1} * pk_2^{c_2}`.
  An attacker perturbs `(s_1 + delta, s_2 - delta)` so BOTH individual
  signatures are invalid, yet the unweighted batch sum cancels `delta` and
  accepts (`20/20` forged batches).
- Control: Multiplying each equation by random 128-bit weights `z_1, z_2`
  rejects `100%` of cancelled forgeries (`0/20`).

Primitive : batch verify rogue cancellation
Technique : C588: Schnorr / EdDSA Batch-Verification Rogue Cancellation (Missing Random Weights)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c588_batch_verify_rogue_cancellation.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def h_q(r: int, msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(r.to_bytes(8, "big") + msg).digest(), "big") % Q


def main():
    rng = seeded_rng(297)
    trials = 20
    unweighted_forged = 0
    weighted_ctrl = 0

    for i in range(trials):
        sk1, sk2 = rng.randrange(2, Q - 1), rng.randrange(2, Q - 1)
        pk1, pk2 = pow(G, sk1, P), pow(G, sk2, P)
        k1, k2 = rng.randrange(2, Q - 1), rng.randrange(2, Q - 1)
        r1, r2 = pow(G, k1, P), pow(G, k2, P)
        c1 = h_q(r1, f"m1-{i}".encode())
        c2 = h_q(r2, f"m2-{i}".encode())
        s1 = (k1 + c1 * sk1) % Q
        s2 = (k2 + c2 * sk2) % Q

        # Perturb both signatures by +delta / -delta so neither is individually valid
        delta = rng.randrange(1, Q - 1)
        s1_bad = (s1 + delta) % Q
        s2_bad = (s2 - delta) % Q
        assert pow(G, s1_bad, P) != (r1 * pow(pk1, c1, P)) % P

        # Unweighted batch check: delta cancels -> ACCEPTS invalid signatures!
        lhs_u = pow(G, (s1_bad + s2_bad) % Q, P)
        rhs_u = (r1 * r2 % P) * pow(pk1, c1, P) % P * pow(pk2, c2, P) % P
        if lhs_u == rhs_u:
            unweighted_forged += 1

        # Control: random per-signature weights z1, z2
        z1, z2 = rng.randrange(2, Q - 1), rng.randrange(2, Q - 1)
        lhs_w = pow(G, (z1 * s1_bad + z2 * s2_bad) % Q, P)
        rhs_w = (
            pow(r1, z1, P) * pow(r2, z2, P) % P
            * pow(pk1, (z1 * c1) % Q, P) % P
            * pow(pk2, (z2 * c2) % Q, P) % P
        )
        if lhs_w == rhs_w:
            weighted_ctrl += 1

    assert unweighted_forged == trials and weighted_ctrl == 0
    print(f"c588_batch_verify_rogue_cancellation: unweighted_forged={unweighted_forged}/{trials}, random_weights_ctrl={weighted_ctrl}/{trials}")


if __name__ == "__main__":
    main()
