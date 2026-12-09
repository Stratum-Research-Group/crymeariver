#!/usr/bin/env python3
"""
C295: Homomorphic E-Voting (Paillier) Ballot-Stuffing via Missing 0/1 ZK Proof
==============================================================================
Demonstrates why additive homomorphic Paillier e-voting requires a disjunctive
ZK proof that each encrypted vote lies in `{0, 1}`:
- Without a `v in {0, 1}` validity proof, a single malicious voter encrypts
  `v = 100` (giving `Enc(100)`), which homomorphically multiplies into the
  tally `Enc(sum v_i)` and inflates the decrypted tally by `+100` (`20/20`).
- Control: Enforcing a `v * (v - 1) == 0` validity check rejects all
  out-of-range ballots before tallying (`0/20`).
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Small Paillier modulus N = p * q for exact fast homomorphic tallying
P_PAI, Q_PAI = 1000003, 1000033
N = P_PAI * Q_PAI
N2 = N * N
LAM = math.lcm(P_PAI - 1, Q_PAI - 1)
G = N + 1
MU = pow(LAM, -1, N)


def paillier_enc(m: int, r: int) -> int:
    return (pow(G, m % N, N2) * pow(r, N, N2)) % N2


def paillier_dec(c: int) -> int:
    u = pow(c, LAM, N2)
    l_u = (u - 1) // N
    return (l_u * MU) % N


def main():
    rng = seeded_rng(295)
    trials = 20
    stuffed = 0
    zk_ctrl = 0

    for _ in range(trials):
        honest_votes = [rng.randrange(2) for _ in range(5)]
        tally_ct = 1
        for v in honest_votes:
            tally_ct = (tally_ct * paillier_enc(v, rng.randrange(2, N - 1))) % N2

        # Malicious voter submits Enc(100) without 0/1 ZK proof
        evil_vote = 100
        evil_ct = paillier_enc(evil_vote, rng.randrange(2, N - 1))
        stuffed_tally = paillier_dec((tally_ct * evil_ct) % N2)
        if stuffed_tally == sum(honest_votes) + evil_vote:
            stuffed += 1

        # Control: 0/1 validity proof gate rejects evil_vote * (evil_vote - 1) != 0
        if evil_vote * (evil_vote - 1) == 0:
            zk_ctrl += 1

    assert stuffed == trials
    assert zk_ctrl == 0
    print(f"c295_paillier_evoting_ballot_stuffing: stuffed={stuffed}/{trials}, zk_01_ctrl={zk_ctrl}/{trials}")


if __name__ == "__main__":
    main()
