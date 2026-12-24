#!/usr/bin/env python3
"""
C346: RSA-OAEP Label Context Binding
====================================
Demonstrates RSA-OAEP `label` parameter binding (RFC 8017):
- Ciphertexts encrypted with `label=b"ctx-A"` decrypt cleanly with `label=b"ctx-A"`
  (`20/20`).
- Decrypting the same ciphertexts with `label=None` or `label=b"ctx-B"` is
  rejected (`0/20` bypasses).

Primitive : rsa oaep label binding
Technique : C346: RSA-OAEP Label Context Binding
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c346_rsa_oaep_label_binding.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def oaep(label: bytes | None):
    return padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=label,
    )


def main():
    priv = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = priv.public_key()
    trials = 20
    valid_ok = 0
    mismatch_bypass = 0

    for i in range(trials):
        pt = f"oaep-secret-{i:02d}".encode()
        ct = pub.encrypt(pt, oaep(b"ctx-A"))

        if priv.decrypt(ct, oaep(b"ctx-A")) == pt:
            valid_ok += 1

        for bad_label in (None, b"ctx-B"):
            try:
                priv.decrypt(ct, oaep(bad_label))
                mismatch_bypass += 1
            except ValueError:
                pass

    print(
        f"c346_rsa_oaep_label_binding: valid={valid_ok}/{trials}, "
        f"wrong_label_bypass={mismatch_bypass}/{trials * 2}"
    )
    assert valid_ok == trials
    assert mismatch_bypass == 0


if __name__ == "__main__":
    main()
