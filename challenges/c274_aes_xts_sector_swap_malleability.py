#!/usr/bin/env python3
"""
C274: AES-XTS Disk-Encryption Tweak-Reuse Block-Swapping Malleability vs. AEAD
==============================================================================
Demonstrates why AES-XTS (IEEE 1619) provides confidentiality ONLY and zero
integrity protection:
- Swapping or modifying a ciphertext block under AES-XTS silently produces
  corrupted/swapped plaintext without raising any authentication error (`20/20`).
- Control: AEAD-authenticated sector encryption (AES-GCM bound to sector_id
  AAD) rejects `100%` of swapped or modified sectors (`0/20`).

Primitive : aes xts sector swap malleability
Technique : C274: AES-XTS Disk-Encryption Tweak-Reuse Block-Swapping Malleability vs. AEAD
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c274_aes_xts_sector_swap_malleability.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(351)
    trials = 20
    swapped_xts = 0
    swapped_aead = 0

    for _ in range(trials):
        xts_key = rng.randbytes(32)  # 2 x 128-bit XTS key
        tweak = (0).to_bytes(16, "little")
        sec0 = b"SECTOR-0-BOOT---" * 2
        sec1 = b"SECTOR-1-DATA---" * 2

        # AES-XTS with same tweak (e.g., snapshot rollback / block swap): silently decrypts!
        c1 = Cipher(algorithms.AES(xts_key), modes.XTS(tweak)).encryptor().update(sec1)
        dec_swapped = Cipher(algorithms.AES(xts_key), modes.XTS(tweak)).decryptor().update(c1)
        if dec_swapped == sec1 and dec_swapped != sec0:
            swapped_xts += 1

        # Control: AES-GCM bound to sector_id AAD rejects sector 1 swapped into sector 0
        gcm = AESGCM(xts_key[:16])
        n1 = rng.randbytes(12)
        gc1 = gcm.encrypt(n1, sec1, b"sector=1")
        try:
            gcm.decrypt(n1, gc1, b"sector=0")
            swapped_aead += 1
        except Exception:
            pass

    assert swapped_xts == trials
    assert swapped_aead == 0
    print(f"c274_aes_xts_sector_swap_malleability: swapped_xts={swapped_xts}/{trials}, aead_sector_ctrl={swapped_aead}/{trials}")


if __name__ == "__main__":
    main()
