#!/usr/bin/env python3
"""
C343: TLS 1.3 KeyUpdate Non-Atomic Sequence Reset Nonce Reuse vs. RFC 8446
==========================================================================
Demonstrates why RFC 8446 Section 4.6.3 requires an atomic `(key_next, seq=0)`
transition on `KeyUpdate`:
- If a buggy TLS 1.3 implementation resets `seq = 0` without atomically
  rotating the traffic key `K`, the next record reuses `(K, IV ^ 0)` and
  leaks `P_0 ^ P_new` (`20/20` keystream leaks).
- Control: Atomic RFC 8446 `KeyUpdate` (`K_next = HKDF-Expand-Label(K, "traffic upd")`,
  `seq = 0`) eliminates nonce reuse (`0/20`).
"""

KIND = "attack"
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
    rng = seeded_rng(343)
    trials = 20
    leaked_non_atomic = 0
    leaked_rfc8446 = 0

    for _ in range(trials):
        k0 = rng.randbytes(16)
        iv = rng.randbytes(12)
        p0 = rng.randbytes(16)
        p_next = rng.randbytes(16)

        gcm0 = AESGCM(k0)
        c0 = gcm0.encrypt(iv, p0, None)[:16]
        # Buggy KeyUpdate: seq reset to 0 while still encrypting with k0!
        c_bug = gcm0.encrypt(iv, p_next, None)[:16]
        if bytes(a ^ b for a, b in zip(c0, c_bug)) == bytes(a ^ b for a, b in zip(p0, p_next)):
            leaked_non_atomic += 1

        # Control: atomic RFC 8446 traffic-secret update + seq=0
        k1 = hmac.new(k0, b"tls13 traffic upd", hashlib.sha256).digest()[:16]
        c_safe = AESGCM(k1).encrypt(iv, p_next, None)[:16]
        if bytes(a ^ b for a, b in zip(c0, c_safe)) == bytes(a ^ b for a, b in zip(p0, p_next)):
            leaked_rfc8446 += 1

    assert leaked_non_atomic == trials
    assert leaked_rfc8446 == 0
    print(f"c343_tls13_keyupdate_seq_reset: leaked_non_atomic={leaked_non_atomic}/{trials}, rfc8446_ctrl={leaked_rfc8446}/{trials}")


if __name__ == "__main__":
    main()
