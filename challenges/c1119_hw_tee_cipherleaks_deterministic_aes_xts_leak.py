#!/usr/bin/env python3
"""
C1119: AMD SEV-SNP Cipherleaks Deterministic Ciphertext Equality Side-Channel
============================================================================
In deterministic memory encryption (AES-XEX without per-write randomization),
an untrusted hypervisor observing repeated writes to the same guest physical
address can detect whether two plaintext blocks are identical (`C_t1 == C_t2`)
and infer secret branch outcomes inside the confidential VM!
Fix: use constant-time / memory-oblivious writes or randomized per-write tweaks.

Primitive : hw tee cipherleaks deterministic aes xts leak
Technique : C1119: AMD SEV-SNP Cipherleaks Deterministic Ciphertext Equality Side-Channel
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1119_hw_tee_cipherleaks_deterministic_aes_xts_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def enc_det(key: bytes, gpa: int, pt: bytes) -> bytes:
    return hashlib.sha256(key + gpa.to_bytes(8, "big") + pt).digest()[:16]


def enc_rand(key: bytes, gpa: int, nonce: int, pt: bytes) -> bytes:
    return hashlib.sha256(key + gpa.to_bytes(8, "big") + nonce.to_bytes(8, "big") + pt).digest()[:16]


def main():
    key = b"sev-snp-vm-memory-key-32bytes!!!"
    gpa = 0x1000
    secret_zero = b"\x00" * 16
    secret_one = b"\x01" + b"\x00" * 15

    # Deterministic memory encryption leaks equality of consecutive writes at same GPA!
    c1 = enc_det(key, gpa, secret_zero)
    c2 = enc_det(key, gpa, secret_zero)
    c3 = enc_det(key, gpa, secret_one)
    assert c1 == c2 and c1 != c3

    # Randomized tweak per write hides plaintext equality
    r1 = enc_rand(key, gpa, 1, secret_zero)
    r2 = enc_rand(key, gpa, 2, secret_zero)
    assert r1 != r2

    print(
        "c1119_hw_tee_cipherleaks_deterministic_aes_xts_leak: deterministic GPA encryption leaked "
        "plaintext equality (c1==c2!=c3); per-write randomized tweak hides PASS"
    )
    return {"challenge": "C813", "status": "PASS"}


if __name__ == "__main__":
    main()
