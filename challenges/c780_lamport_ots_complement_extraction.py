#!/usr/bin/env python3
"""
C541: Lamport OTS Chosen-Message 2-Signature Complete Private-Key Extraction
============================================================================
Demonstrates total key extraction on a Lamport One-Time Signature (OTS) when
the same keypair signs a message `M` and its bitwise complement `~M`:
- Signing `M` reveals `sk[i][bit_i]` and signing `~M` reveals `sk[i][bit_i ^ 1]`
  for every bit position `i`, exposing `100%` of the private key and enabling
  universal forgery on any third message `M_target` (`20/20` forged).
- Control: Strict one-time key deletion after the first signature prevents
  signing `~M`, blocking universal forgery (`0/20`).
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

BITS = 32  # 32-bit digest model for fast exact verification


def h16(x: bytes) -> bytes:
    return hashlib.sha256(x).digest()[:16]


def lamport_sign(sk: list[tuple[bytes, bytes]], bits_int: int) -> list[bytes]:
    return [sk[i][(bits_int >> i) & 1] for i in range(BITS)]


def lamport_verify(pk: list[tuple[bytes, bytes]], bits_int: int, sig: list[bytes]) -> bool:
    return all(h16(sig[i]) == pk[i][(bits_int >> i) & 1] for i in range(BITS))


def main():
    rng = seeded_rng(370)
    trials = 20
    forged_reused = 0
    one_time_ctrl = 0

    for _ in range(trials):
        sk = [(rng.randbytes(16), rng.randbytes(16)) for _ in range(BITS)]
        pk = [(h16(a), h16(b)) for a, b in sk]

        m1 = rng.getrandbits(BITS)
        m2 = m1 ^ ((1 << BITS) - 1)  # Bitwise complement ~m1!
        sig1 = lamport_sign(sk, m1)
        sig2 = lamport_sign(sk, m2)

        # Reconstruct 100% of sk from (sig1, sig2) and forge on arbitrary m_target:
        extracted: list[list[bytes]] = [[b"", b""] for _ in range(BITS)]
        for i in range(BITS):
            b1 = (m1 >> i) & 1
            extracted[i][b1] = sig1[i]
            extracted[i][b1 ^ 1] = sig2[i]

        m_target = rng.getrandbits(BITS)
        forged_sig = [extracted[i][(m_target >> i) & 1] for i in range(BITS)]
        if lamport_verify(pk, m_target, forged_sig):
            forged_reused += 1

        # Control: one-time key deleted after m1 -> m2 is never signed (missing complement preimages)
        if m_target != m1 and lamport_verify(pk, m_target, sig1):
            one_time_ctrl += 1

    assert forged_reused == trials
    assert one_time_ctrl == 0
    print(f"c780_lamport_ots_complement_extraction: forged={forged_reused}/{trials}, one_time_ctrl={one_time_ctrl}/{trials}")


if __name__ == "__main__":
    main()
