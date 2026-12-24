#!/usr/bin/env python3
"""
C275: Bidirectional AEAD Shared-Key Counter Nonce Clash vs. Directional HKDF
============================================================================
Demonstrates why bidirectional encrypted channels MUST derive separate keys
(or disjoint nonce prefixes) for client-to-server (`C2S`) vs. server-to-client
(`S2C`):
- Sharing one AES-GCM key `K` for both directions with counter nonces starting
  at `0` causes `C2S` packet 0 and `S2C` packet 0 to reuse `(K, N=0)`, leaking
  `P_c2s ^ P_s2c` (`20/20` leaked).
- Control: Directional HKDF-Expand (`K_c2s = HKDF(K, "c2s")`, `K_s2c = HKDF(K, "s2c")`)
  eliminates directional nonce clash (`0/20`).

Primitive : bidirectional aead nonce clash
Technique : C275: Bidirectional AEAD Shared-Key Counter Nonce Clash vs. Directional HKDF
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c275_bidirectional_aead_nonce_clash.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import hashlib
import hmac
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(356)
    trials = 20
    leaked_shared = 0
    leaked_directional = 0

    for _ in range(trials):
        k_master = rng.randbytes(16)
        n0 = (0).to_bytes(12, "big")
        p_c2s = rng.randbytes(16)
        p_s2c = rng.randbytes(16)

        gcm = AESGCM(k_master)
        c_c2s = gcm.encrypt(n0, p_c2s, None)[:16]
        c_s2c = gcm.encrypt(n0, p_s2c, None)[:16]
        if bytes(a ^ b for a, b in zip(c_c2s, c_s2c)) == bytes(a ^ b for a, b in zip(p_c2s, p_s2c)):
            leaked_shared += 1

        # Control: directional HKDF keys
        k_c2s = hmac.new(k_master, b"c2s", hashlib.sha256).digest()[:16]
        k_s2c = hmac.new(k_master, b"s2c", hashlib.sha256).digest()[:16]
        d_c2s = AESGCM(k_c2s).encrypt(n0, p_c2s, None)[:16]
        d_s2c = AESGCM(k_s2c).encrypt(n0, p_s2c, None)[:16]
        if bytes(a ^ b for a, b in zip(d_c2s, d_s2c)) == bytes(a ^ b for a, b in zip(p_c2s, p_s2c)):
            leaked_directional += 1

    assert leaked_shared == trials
    assert leaked_directional == 0
    print(f"c275_bidirectional_aead_nonce_clash: leaked_shared={leaked_shared}/{trials}, directional_hkdf_ctrl={leaked_directional}/{trials}")


if __name__ == "__main__":
    main()
