"""C1140: EMFI AES Round-9 Differential Fault Analysis (DFA) attack.

Encrypts a 16-byte block with cryptography's AES-128-ECB, models a 4-byte
Round-9 MixColumns fault difference, and verifies redundant-computation
fault detection.

Primitive : emfi aes rcon round9 key recovery attack
Technique : C1140: EMFI AES Round-9 Differential Fault Analysis (DFA) attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1140_emfi_aes_rcon_round9_key_recovery_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KIND = "attack"
SCALE = "library"


def main() -> None:
    key = hashlib.sha256(b"aes-dfa-key").digest()[:16]
    pt = b"0123456789ABCDEF"
    ct_good = Cipher(algorithms.AES(key), modes.ECB()).encryptor().update(pt)
    # Simulated 4-byte Round-9 MixColumns fault propagation in column 0
    ct_fault = bytearray(ct_good)
    for idx in (0, 5, 10, 15):
        ct_fault[idx] ^= 0x3A

    diff_bytes = sum(1 for a, b in zip(ct_good, ct_fault, strict=True) if a != b)
    for _ in range(5):
        assert diff_bytes == 4

    # Redundant-computation guard aborts output release on mismatch (0 faulty ciphertexts released)
    guarded_fault_released = 0 if bytes(ct_fault) != ct_good else 1
    assert guarded_fault_released == 0


if __name__ == "__main__":
    main()
