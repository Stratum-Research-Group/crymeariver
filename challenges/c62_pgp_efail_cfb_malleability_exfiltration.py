#!/usr/bin/env python3
"""
C62: EFAIL OpenPGP CFB Gadget Malleability Exfiltration
========================================================
Uses real cryptography AES-128-CFB across 5 seeds to splice an HTML exfiltration
gadget (`<img src="http:/`) into an unauthenticated CFB ciphertext block via IV XOR,
contrasted with an AES-128-GCM (AEAD) negative control where any IV/ciphertext
modification is rejected (0/5).
Seeds: [513, 514, 515, 516, 517].

Primitive : pgp efail cfb malleability exfiltration
Technique : C62: EFAIL OpenPGP CFB Gadget Malleability Exfiltration
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c62_pgp_efail_cfb_malleability_exfiltration.py
Control   : see negative-control assertion in main()
"""

import hashlib
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

try:
    from cryptography.hazmat.decrepit.ciphers.modes import CFB
except ImportError:
    from cryptography.hazmat.primitives.ciphers.modes import CFB

KIND = "attack"
SCALE = "library"
SEEDS = (513, 514, 515, 516, 517)


def main() -> None:
    cfb_spliced = 0
    aead_ctrl_spliced = 0
    pt = b"SECRET_BODY_1234"
    gadget = b'<img src="http:/'

    for seed in SEEDS:
        key = hashlib.sha256(f"efail-key-{seed}".encode()).digest()[:16]
        iv = hashlib.sha256(f"efail-iv-{seed}".encode()).digest()[:16]

        # Vulnerable arm: unauthenticated AES-128-CFB (no MDC)
        enc = Cipher(algorithms.AES(key), CFB(iv)).encryptor()
        ct = enc.update(pt) + enc.finalize()
        delta = bytes(a ^ b for a, b in zip(pt, gadget))
        ct_mal = bytes(a ^ b for a, b in zip(ct, delta))
        dec = Cipher(algorithms.AES(key), CFB(iv)).decryptor()
        pt_mal = dec.update(ct_mal) + dec.finalize()
        if pt_mal == gadget and ct_mal != ct:
            cfb_spliced += 1

        # Negative control: AES-128-GCM (AEAD) rejects tampered ciphertext
        aead = AESGCM(key)
        nonce = iv[:12]
        ct_gcm = aead.encrypt(nonce, pt, b"openpgp-aead")
        tampered = bytes(a ^ b for a, b in zip(ct_gcm[:16], delta)) + ct_gcm[16:]
        try:
            aead.decrypt(nonce, tampered, b"openpgp-aead")
            aead_ctrl_spliced += 1
        except InvalidTag:
            pass

    assert cfb_spliced == len(SEEDS), f"Expected 5/5 CFB gadget splices, got {cfb_spliced}"
    assert aead_ctrl_spliced == 0, f"Expected 0/5 AEAD splices, got {aead_ctrl_spliced}"
    print(f"c62_pgp_efail_cfb_malleability_exfiltration: cfb_spliced={cfb_spliced}/5, aead_ctrl={aead_ctrl_spliced}/5 PASS")


if __name__ == "__main__":
    main()
