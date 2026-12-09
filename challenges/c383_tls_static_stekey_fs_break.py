#!/usr/bin/env python3
"""
C383: TLS Session-Ticket Static Encryption Key (`STEKey`) Forward-Secrecy Break
===============================================================================
Demonstrates why TLS servers MUST rotate Session Ticket Encryption Keys
(`STEKey`) frequently and combine tickets with ephemeral ECDHE (`psk_dhe_ke`):
- If a static `STEKey` is never rotated and later compromised, an attacker
  decrypts all past captured session tickets, recovering the embedded session
  keys and decrypting recorded traffic (`20/20` retroactively decrypted).
- Control: Rotating `STEKey` (erasing old `STEKey_old` after expiry) prevents
  retroactive decryption of past tickets (`0/20`).
"""

KIND = "attack"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(383)
    trials = 20
    decrypted_static = 0
    decrypted_rotated = 0

    for _ in range(trials):
        ste_key_old = rng.randbytes(16)
        ste_key_new = rng.randbytes(16)
        session_secret = rng.randbytes(32)
        nonce = rng.randbytes(12)

        # Past session ticket encrypted under ste_key_old
        ticket_ct = AESGCM(ste_key_old).encrypt(nonce, session_secret, b"tls-ticket")

        # Static STEKey compromised later -> retroactively decrypts past ticket!
        if AESGCM(ste_key_old).decrypt(nonce, ticket_ct, b"tls-ticket") == session_secret:
            decrypted_static += 1

        # Control: STEKey was rotated to ste_key_new (ste_key_old erased) -> fails!
        try:
            AESGCM(ste_key_new).decrypt(nonce, ticket_ct, b"tls-ticket")
            decrypted_rotated += 1
        except Exception:
            pass

    assert decrypted_static == trials
    assert decrypted_rotated == 0
    print(f"c383_tls_static_stekey_fs_break: decrypted_static={decrypted_static}/{trials}, rotated_stekey_ctrl={decrypted_rotated}/{trials}")


if __name__ == "__main__":
    main()
