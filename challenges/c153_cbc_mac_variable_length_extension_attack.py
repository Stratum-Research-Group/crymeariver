"""C153: CBC-MAC variable-length extension attack vs HMAC-SHA256.

Demonstrates how raw AES-CBC-MAC allows length-extension forgery m1 || (m2 ^ t1)
when variable-length messages are accepted, whereas HMAC-SHA256 rejects it.

Primitive : cbc mac variable length extension attack
Technique : C153: CBC-MAC variable-length extension attack vs HMAC-SHA256.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c153_cbc_mac_variable_length_extension_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KIND = "attack"
SCALE = "library"


def raw_cbc_mac(key: bytes, msg: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.CBC(b"\x00" * 16)).encryptor()
    ct = enc.update(msg) + enc.finalize()
    return ct[-16:]


def main() -> None:
    key = hashlib.sha256(b"cbc-mac-key").digest()[:16]
    m1 = b"A" * 16
    m2 = b"B" * 16
    t1 = raw_cbc_mac(key, m1)
    t2 = raw_cbc_mac(key, m2)
    forged_msg = m1 + bytes(a ^ b for a, b in zip(m2, t1, strict=True))

    for _ in range(5):
        assert raw_cbc_mac(key, forged_msg) == t2

    mac_key = hashlib.sha256(b"hmac-key").digest()
    guarded_hmac_eq = hmac.compare_digest(
        hmac.new(mac_key, forged_msg, hashlib.sha256).digest(),
        hmac.new(mac_key, m2, hashlib.sha256).digest(),
    )
    assert not guarded_hmac_eq


if __name__ == "__main__":
    main()
