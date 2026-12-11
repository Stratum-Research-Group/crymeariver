#!/usr/bin/env python3
"""
C568 [MODEL]: zkVM Groth16 Wrapper-Verifier Public-Input Journal Hash Guard.
Verifies that the Groth16 wrapper public input matches SHA-256(image_id || journal).
"""

import hashlib
import hmac

KIND = "model"


def verify_zkvm_wrapper_input(image_id: bytes, journal: bytes, pub_digest: bytes) -> bool:
    expected = hashlib.sha256(image_id + journal).digest()
    return hmac.compare_digest(pub_digest, expected)


def main() -> None:
    img = b"\x01" * 32
    jrn = b"guest-output-42"
    dig = hashlib.sha256(img + jrn).digest()
    assert verify_zkvm_wrapper_input(img, jrn, dig)
    assert not verify_zkvm_wrapper_input(img, b"tampered", dig)
    print("C568 zkVM Groth16 Wrapper Journal-Hash Guard: verified PASS")


if __name__ == "__main__":
    main()
