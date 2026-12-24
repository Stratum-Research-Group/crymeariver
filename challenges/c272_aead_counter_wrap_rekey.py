#!/usr/bin/env python3
"""
C272: AEAD Transport 16-Bit Sequence-Counter Nonce Wrap-Around vs. Rekey Limit
==============================================================================
Demonstrates catastrophic nonce reuse when a transport protocol derives nonces
from a narrow counter without enforcing a rekey limit before overflow:
- Wrapping a 16-bit sequence counter (`seq = (seq + 1) & 0xFFFF`) reuses
  `(K, N=0)` on packet 65536, leaking `P_0 ^ P_65536` (`20/20` keystream leaks).
- Control: Enforcing a strict rekey limit (`seq < 0xFFFF`) before wrap-around
  rotates the key and prevents nonce reuse (`0/20`).

Primitive : aead counter wrap rekey
Technique : C272: AEAD Transport 16-Bit Sequence-Counter Nonce Wrap-Around vs. Rekey Limit
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c272_aead_counter_wrap_rekey.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(335)
    trials = 20
    leaked_wrapped = 0
    leaked_rekeyed = 0

    for _ in range(trials):
        k1 = rng.randbytes(16)
        k2 = rng.randbytes(16)
        p0 = rng.randbytes(16)
        p1 = rng.randbytes(16)
        nonce_0 = (0).to_bytes(12, "big")
        nonce_wrap = (65536 & 0xFFFF).to_bytes(12, "big")  # Wraps back to 0!

        gcm1 = AESGCM(k1)
        c0 = gcm1.encrypt(nonce_0, p0, None)[:16]
        c1_wrap = gcm1.encrypt(nonce_wrap, p1, None)[:16]
        if bytes(a ^ b for a, b in zip(c0, c1_wrap)) == bytes(a ^ b for a, b in zip(p0, p1)):
            leaked_wrapped += 1

        # Control: rekey to k2 before counter wrap
        c1_rekey = AESGCM(k2).encrypt(nonce_wrap, p1, None)[:16]
        if bytes(a ^ b for a, b in zip(c0, c1_rekey)) == bytes(a ^ b for a, b in zip(p0, p1)):
            leaked_rekeyed += 1

    assert leaked_wrapped == trials
    assert leaked_rekeyed == 0
    print(f"c272_aead_counter_wrap_rekey: leaked_wrapped={leaked_wrapped}/{trials}, rekey_limit_ctrl={leaked_rekeyed}/{trials}")


if __name__ == "__main__":
    main()
