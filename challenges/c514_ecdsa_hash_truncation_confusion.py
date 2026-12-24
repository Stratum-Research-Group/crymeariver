#!/usr/bin/env python3
"""
C514: ECDSA Raw-Message Truncation Confusion Forgery
====================================================
When a buggy ECDSA wrapper passes raw messages directly (truncated to 32 bytes)
instead of hashing them with SHA-256, any message sharing the same 32-byte
prefix (e.g., appending `;admin=true` after byte 32) verifies under the exact
same ECDSA signature:
- Attack: `20/20` extended messages verify under the original signature when
  the verifier truncates raw messages to 32 bytes.
- Control: `0/20` extended messages verify under standard SHA-256 ECDSA.

Primitive : ecdsa hash truncation confusion
Technique : C514: ECDSA Raw-Message Truncation Confusion Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c514_ecdsa_hash_truncation_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, utils


def main():
    trials = 20
    forged = 0
    sha256_ctrl = 0

    for i in range(trials):
        priv = ec.generate_private_key(ec.SECP256R1())
        pub = priv.public_key()
        m_legit = f"ACTION=READ;USER=ALICE_{i:04d}_____".encode()
        assert len(m_legit) == 32
        m_forged = m_legit + b";ROLE=ADMIN;TRANSFER=ALL"

        # Buggy: signs raw 32-byte prefix via Prehashed without hashing full message
        sig_bug = priv.sign(m_legit[:32], ec.ECDSA(utils.Prehashed(hashes.SHA256())))
        try:
            pub.verify(sig_bug, m_forged[:32], ec.ECDSA(utils.Prehashed(hashes.SHA256())))
            forged += 1
        except InvalidSignature:
            pass

        # Control: standard ECDSA-SHA256 hashes the entire message
        sig_good = priv.sign(m_legit, ec.ECDSA(hashes.SHA256()))
        try:
            pub.verify(sig_good, m_forged, ec.ECDSA(hashes.SHA256()))
            sha256_ctrl += 1
        except InvalidSignature:
            pass

    print(f"c514_ecdsa_hash_truncation_confusion: forged={forged}/{trials}, sha256_ctrl={sha256_ctrl}/{trials}")
    assert forged == trials
    assert sha256_ctrl == 0
    return {"forged": forged, "sha256_ctrl": sha256_ctrl}


if __name__ == "__main__":
    main()
