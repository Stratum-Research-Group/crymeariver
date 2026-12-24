#!/usr/bin/env python3
"""
C306: AES-CBC-R — Arbitrary Ciphertext Forgery via Padding Oracle
=================================================================
Demonstrates Rizzo & Duong's CBC-R attack (using a PKCS#7 padding oracle in
reverse to encrypt an arbitrary attacker-chosen plaintext block without knowing
the AES key):
- Starting from a random ciphertext block `C_1`, the attacker recovers the
  intermediate state `I_1 = AES_K^{-1}(C_1)` byte-by-byte via the padding
  oracle, then sets `IV = I_1 ^ P_target` so `(IV, C_1)` decrypts cleanly to
  `P_target` (`5/5` arbitrary blocks forged).
- Control: Authenticated encryption (AES-GCM) rejects all forged ciphertexts
  (`0/5` accepted).

Primitive : aes cbcr arbitrary forgery
Technique : C306: AES-CBC-R — Arbitrary Ciphertext Forgery via Padding Oracle
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c306_aes_cbcr_arbitrary_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def pkcs7_valid(block: bytes) -> bool:
    pad = block[-1]
    if pad < 1 or pad > 16:
        return False
    return all(b == pad for b in block[-pad:])


def cbc_decrypt_block(key: bytes, iv: bytes, ct: bytes) -> bytes:
    dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    return dec.update(ct) + dec.finalize()


def recover_intermediate(oracle, ct_block: bytes) -> bytes:
    inter = bytearray(16)
    for idx in range(15, -1, -1):
        pad_val = 16 - idx
        iv = bytearray(16)
        for j in range(idx + 1, 16):
            iv[j] = inter[j] ^ pad_val
        for guess in range(256):
            iv[idx] = guess
            if oracle(bytes(iv), ct_block):
                # Disambiguate last byte if pad_val == 1
                if pad_val == 1 and idx > 0:
                    iv2 = bytearray(iv)
                    iv2[idx - 1] ^= 1
                    if not oracle(bytes(iv2), ct_block):
                        continue
                inter[idx] = guess ^ pad_val
                break
    return bytes(inter)


def main():
    rng = seeded_rng(279)
    trials = 5
    forged_cbcr = 0
    gcm_ctrl = 0

    for i in range(trials):
        key = rng.randbytes(16)
        c1 = rng.randbytes(16)
        def oracle(iv, ct, k=key):
            return pkcs7_valid(cbc_decrypt_block(k, iv, ct))

        # CBC-R: recover I_1 = D_K(C_1) and craft IV = I_1 ^ P_target
        inter = recover_intermediate(oracle, c1)
        p_target = f"ADMIN=TRUE;ID={i:02d}".encode()
        iv_forged = bytes(a ^ b for a, b in zip(inter, p_target))
        if cbc_decrypt_block(key, iv_forged, c1) == p_target:
            forged_cbcr += 1

        # Control: AES-GCM rejects forged ciphertext/nonce
        gcm = AESGCM(key)
        try:
            gcm.decrypt(iv_forged[:12], c1 + b"\x00" * 16, None)
            gcm_ctrl += 1
        except Exception:
            pass

    assert forged_cbcr == trials
    assert gcm_ctrl == 0
    print(f"c306_aes_cbcr_arbitrary_forgery: forged={forged_cbcr}/{trials}, aesgcm_ctrl={gcm_ctrl}/{trials}")


if __name__ == "__main__":
    main()
