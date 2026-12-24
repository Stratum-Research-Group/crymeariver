"""C1139: Voltage-glitch AES-GCM tag comparison bypass attack.

Encrypts 5 seeded messages with cryptography's AESGCM, shows that forged
tags fail InvalidTag verification, and models constant-time
hmac.compare_digest checks.

Primitive : voltage glitch gcm tag attack
Technique : C1139: Voltage-glitch AES-GCM tag comparison bypass attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1139_voltage_glitch_gcm_tag_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import hmac

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def main() -> None:
    rng = seeded_rng(905)
    key = hashlib.sha256(b"glitch-gcm-key").digest()
    aead = AESGCM(key)
    def _gcm_rejects(nonce: bytes, forged: bytes) -> bool:
        try:
            aead.decrypt(nonce, forged, b"hdr")
            return False
        except InvalidTag:
            return True

    for _ in range(5):
        nonce = rng.randbytes(12)
        ct = aead.encrypt(nonce, rng.randbytes(16), b"hdr")
        forged = ct[:-1] + bytes([ct[-1] ^ 0x01])
        guarded_rejected = _gcm_rejects(nonce, forged)
        assert guarded_rejected
        assert not hmac.compare_digest(ct[-16:], forged[-16:])


if __name__ == "__main__":
    main()
