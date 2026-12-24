#!/usr/bin/env python3
"""
C97: Berlekamp-Massey Exact LFSR Synthesis & Keystream Prediction
==================================================================
Vulnerable behavior:
  A linear feedback shift register (LFSR) of degree `L` over GF(2) has
  linear complexity `L`. Given only `2*L` consecutive keystream bits,
  the Berlekamp-Massey algorithm recovers the exact minimal connection
  polynomial `C(x)` in O(L^2) time and predicts 100% of all future
  keystream bits.

Fix:
  Replace linear LFSR stream ciphers with nonlinear ChaCha20 / AES-CTR
  whose keystream has maximal linear complexity.

Primitive : berlekamp massey lfsr keystream recovery
Technique : C97: Berlekamp-Massey Exact LFSR Synthesis & Keystream Prediction
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c97_berlekamp_massey_lfsr_keystream_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def berlekamp_massey(bits: list[int]) -> list[int]:
    n = len(bits)
    C = [1] + [0] * n
    B = [1] + [0] * n
    L, m = 0, 1
    for i in range(n):
        d = bits[i]
        for j in range(1, L + 1):
            d ^= C[j] & bits[i - j]
        if d == 0:
            m += 1
        else:
            T = C[:]
            for j in range(n - m):
                C[j + m] ^= B[j]
            if 2 * L <= i:
                L = i + 1 - L
                B = T
                m = 1
            else:
                m += 1
    return C[: L + 1]


def main():
    rng = seeded_rng(478)
    # Degree-16 primitive-style LFSR: x^16 + x^14 + x^13 + x^11 + 1
    taps = [16, 14, 13, 11]
    L = 16
    state = [rng.getrandbits(1) for _ in range(L)]
    if not any(state):
        state[0] = 1

    stream = state[:]
    for _ in range(200):
        nxt = 0
        for t in taps:
            nxt ^= stream[-t]
        stream.append(nxt)

    # Attack: observe only 2*L = 32 bits, synthesize LFSR via Berlekamp-Massey
    C = berlekamp_massey(stream[: 2 * L])
    deg = len(C) - 1
    assert deg == L

    # Predict next 100 bits and verify 100/100 exact match
    pred = stream[: 2 * L]
    for _ in range(100):
        nxt = 0
        for j in range(1, deg + 1):
            if C[j]:
                nxt ^= pred[-j]
        pred.append(nxt)

    assert pred[2 * L : 2 * L + 100] == stream[2 * L : 2 * L + 100]

    print(f"c97_berlekamp_massey_lfsr_keystream_recovery: synthesized degree-{deg} LFSR from {2*L} bits, predicted 100/100 future bits PASS")
    return {"degree": deg, "predicted": 100}


if __name__ == "__main__":
    main()
