"""C45: AES-CBC IV bit-flipping attack vs authenticated AES-GCM.

Encrypts a structured plaintext with cryptography's AES-128-CBC, flips IV
bytes to alter the decrypted first block without the key, and contrasts with
AESGCM authentication rejecting any IV/ciphertext tampering.

Primitive : aes cbc bit flipping iv attack
Technique : C45: AES-CBC IV bit-flipping attack vs authenticated AES-GCM.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c45_aes_cbc_bit_flipping_iv_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"
SCALE = "library"


def main() -> None:
    key = hashlib.sha256(b"cbc-bitflip-key").digest()[:16]
    iv = hashlib.sha256(b"cbc-bitflip-iv").digest()[:16]
    pt = b"role=user;admin0"  # 16 bytes

    enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    ct = enc.update(pt) + enc.finalize()

    # Flip last byte of IV to turn '0' into '1' in decrypted block
    evil_iv = bytearray(iv)
    evil_iv[15] ^= ord("0") ^ ord("1")
    for _ in range(5):
        dec = Cipher(algorithms.AES(key), modes.CBC(bytes(evil_iv))).decryptor()
        forged_pt = dec.update(ct) + dec.finalize()
        assert forged_pt == b"role=user;admin1"

    # Guarded AEAD (AES-GCM) rejects nonce/IV tampering
    gcm_ct = AESGCM(key).encrypt(iv[:12], pt, b"")
    evil_gcm_nonce = bytearray(iv[:12])
    evil_gcm_nonce[0] ^= 0x01
    def _gcm_accepts(nonce: bytes) -> bool:
        try:
            AESGCM(key).decrypt(nonce, gcm_ct, b"")
            return True
        except InvalidTag:
            return False

    guarded_accepted = _gcm_accepts(bytes(evil_gcm_nonce))
    assert not guarded_accepted


if __name__ == "__main__":
    main()
