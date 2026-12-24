#!/usr/bin/env python3
"""
C347: RSA-2048 OAEP IND-CPA Randomization & Ciphertext Tamper Rejection
=======================================================================
Verifies RSA-2048 OAEP (SHA-256 / MGF1-SHA256):
- Encrypting the exact same plaintext 20 times produces `20/20` distinct
  ciphertexts (IND-CPA randomized padding).
- `0/20` 1-bit tampered ciphertexts decrypt successfully.

Primitive : rsa oaep ind cpa
Technique : C347: RSA-2048 OAEP IND-CPA Randomization & Ciphertext Tamper Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c347_rsa_oaep_ind_cpa.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pub = priv.public_key()
    oaep = padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None,
    )
    pt = b"rsa-2048-oaep-ind-cpa-payload"
    trials = 20

    cts = set()
    tamper_bypass = 0
    for _ in range(trials):
        ct = pub.encrypt(pt, oaep)
        cts.add(ct)
        assert priv.decrypt(ct, oaep) == pt

        bad_ct = bytes([ct[0] ^ 0x01]) + ct[1:]
        try:
            priv.decrypt(bad_ct, oaep)
            tamper_bypass += 1
        except ValueError:
            pass

    print(
        f"c347_rsa_oaep_ind_cpa: unique_cts={len(cts)}/{trials}, "
        f"tamper_bypass={tamper_bypass}/{trials}"
    )
    assert len(cts) == trials
    assert tamper_bypass == 0
    return {"unique_cts": len(cts), "tamper_bypass": tamper_bypass}


if __name__ == "__main__":
    main()
