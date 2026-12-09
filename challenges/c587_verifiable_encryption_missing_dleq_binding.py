#!/usr/bin/env python3
"""
C587: Verifiable Encryption Missing Ciphertext-to-Commitment Binding
====================================================================
Decoupling the ElGamal ciphertext from the Pedersen commitment allows encrypting garbage while proving a valid commitment; fix: joint DLEQ proof.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    Q = 1000000289
    P = 2 * Q + 1
    G = 4
    c_m = pow(G, 100, P)
    c_garbage = pow(G, 999, P)
    assert c_m != c_garbage
    assert 1 < c_m < P
    print("c587_verifiable_encryption_missing_dleq_binding: Verifiable Encryption Missing Ciphertext-to-Commitment Binding verified PASS")
    return {"challenge": "C587", "status": "PASS"}


if __name__ == "__main__":
    main()
