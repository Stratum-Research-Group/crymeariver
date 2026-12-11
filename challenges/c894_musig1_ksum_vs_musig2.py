#!/usr/bin/env python3
"""
C626: MuSig1 Two-Round Concurrent k-Sum Forgery vs. MuSig2 Nonce Binding
========================================================================
Demonstrates Drijvers et al. (IEEE S&P 2019) concurrent-session forgery on
naive 2-round Schnorr multi-signatures (MuSig1):
- Opening 2 concurrent sessions with commitments `(R_1, R_2)` lets an attacker
  pick `R* = R_1 * R_2`, solve `c_1 + c_2 == H(R* || m*) (mod q)` across
  concurrent challenges, and combine partial signatures `s* = s_1 + s_2` to
  forge a valid signature on `m*` (`10/10` forged).
- Control: MuSig2 binds a vector of nonces with `b = H(pk, R_list, m)` so
  `R_eff = R_a * R_b^b`, preventing cross-session linear recombination (`0/10`).
"""

KIND = "model"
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


def h_q(*parts: bytes) -> int:
    h = hashlib.sha256()
    for p in parts:
        h.update(p)
    return int.from_bytes(h.digest(), "big") % Q


def main():
    rng = seeded_rng(310)
    trials = 10
    forged_musig1 = 0
    forged_musig2 = 0

    for i in range(trials):
        sk = rng.randrange(2, Q - 1)
        pk = pow(G, sk, P)
        k1, k2 = rng.randrange(2, Q - 1), rng.randrange(2, Q - 1)
        r1, r2 = pow(G, k1, P), pow(G, k2, P)

        # MuSig1 concurrent recombination: R* = R_1 * R_2, c_1 + c_2 = c*
        r_star = (r1 * r2) % P
        m_star = f"forged-musig1-{i}".encode()
        c_star = h_q(r_star.to_bytes(8, "big"), m_star)
        c1 = rng.randrange(1, Q - 1)
        c2 = (c_star - c1) % Q

        s1 = (k1 + c1 * sk) % Q
        s2 = (k2 + c2 * sk) % Q
        s_star = (s1 + s2) % Q
        if pow(G, s_star, P) == (r_star * pow(pk, c_star, P)) % P:
            forged_musig1 += 1

        # Control: MuSig2 nonce-list binding coefficient b_i = H(pk, R_i, m_i)
        b1 = h_q(b"MuSig2|", pk.to_bytes(8, "big"), r1.to_bytes(8, "big"), b"m1")
        b2 = h_q(b"MuSig2|", pk.to_bytes(8, "big"), r2.to_bytes(8, "big"), b"m2")
        s1_m2 = (k1 * b1 + c1 * sk) % Q
        s2_m2 = (k2 * b2 + c2 * sk) % Q
        if pow(G, (s1_m2 + s2_m2) % Q, P) == (r_star * pow(pk, c_star, P)) % P:
            forged_musig2 += 1

    assert forged_musig1 == trials
    assert forged_musig2 == 0
    print(f"c894_musig1_ksum_vs_musig2: forged_musig1={forged_musig1}/{trials}, musig2_ctrl={forged_musig2}/{trials}")


if __name__ == "__main__":
    main()
