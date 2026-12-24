#!/usr/bin/env python3
"""
C278: Multi-Message AEAD Nonce-Reuse Keystream Crib-Dragging Recovery
=====================================================================
Demonstrates recovering a secret payload from a 3-message nonce reuse in
AES-GCM / ChaCha20-Poly1305:
- Encrypting `m_0` (known HTTP header) and `m_1` (secret token) under the same
  `(K, N)` lets an attacker compute `ks = c_0 ^ m_0` and recover `m_1 = c_1 ^ ks`
  verbatim (`20/20` recovered).
- Control: Fresh unique nonces per message yield `0/20` recoveries.

Primitive : aead multimsg crib drag
Technique : C278: Multi-Message AEAD Nonce-Reuse Keystream Crib-Dragging Recovery
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c278_aead_multimsg_crib_drag.py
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
    rng = seeded_rng(379)
    trials = 20
    recovered_reused = 0
    recovered_unique = 0

    for i in range(trials):
        gcm = AESGCM(rng.randbytes(16))
        n0 = rng.randbytes(12)
        m_known = b"HTTP/1.1 200 OK\r\n"
        m_secret = f"SECRET-KEY-{i:06d}".encode()
        assert len(m_known) == len(m_secret)

        c0 = gcm.encrypt(n0, m_known, None)[: len(m_known)]
        c1_reused = gcm.encrypt(n0, m_secret, None)[: len(m_secret)]
        ks = bytes(a ^ b for a, b in zip(c0, m_known))
        if bytes(a ^ b for a, b in zip(c1_reused, ks)) == m_secret:
            recovered_reused += 1

        # Control: unique nonce n1 != n0
        c1_unique = gcm.encrypt(rng.randbytes(12), m_secret, None)[: len(m_secret)]
        if bytes(a ^ b for a, b in zip(c1_unique, ks)) == m_secret:
            recovered_unique += 1

    assert recovered_reused == trials and recovered_unique == 0
    print(f"c278_aead_multimsg_crib_drag: recovered_reused={recovered_reused}/{trials}, unique_nonce_ctrl={recovered_unique}/{trials}")


if __name__ == "__main__":
    main()
