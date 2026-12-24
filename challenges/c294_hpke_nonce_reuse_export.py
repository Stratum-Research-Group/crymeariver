#!/usr/bin/env python3
"""
C294 [MODEL]: HPKE (RFC 9180) Encryption Context, Vector Conformance & Seq Overflow Guard.
Verifies official RFC 9180 Appendix A.1.1 encryption vectors
(DHKEM(X25519, HKDF-SHA256), HKDF-SHA256, AES-128-GCM) across sequence numbers
0, 1, 2, 4, and 255 using cryptography AESGCM, and verifies that sequence-number
exhaustion raises OverflowError before AEAD nonce reuse can occur.

Primitive : hpke nonce reuse export
Technique : C294 [MODEL]: HPKE (RFC 9180) Encryption Context, Vector Conformance & Seq Overflow Guard.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c294_hpke_nonce_reuse_export.py
Control   : see negative-control assertion in main()
"""

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "model"
SCALE = "library"

# Official RFC 9180 Appendix A.1.1 Base Mode Encryption Vectors
RFC9180_A11_KEY = bytes.fromhex("4531685d41d65f03dc48f6b8302c05b0")
RFC9180_A11_BASE_NONCE = bytes.fromhex("56d890e5accaaf011cff4b7d")
RFC9180_A11_PT = bytes.fromhex("4265617574792069732074727574682c20747275746820626561757479")
RFC9180_A11_ENCRYPTIONS = (
    (
        0,
        "436f756e742d30",
        "56d890e5accaaf011cff4b7d",
        "f938558b5d72f1a23810b4be2ab4f84331acc02fc97babc53a52ae8218a355a96d8770ac83d07bea87e13c512a",
    ),
    (
        1,
        "436f756e742d31",
        "56d890e5accaaf011cff4b7c",
        "af2d7e9ac9ae7e270f46ba1f975be53c09f8d875bdc8535458c2494e8a6eab251c03d0c22a56b8ca42c2063b84",
    ),
    (
        2,
        "436f756e742d32",
        "56d890e5accaaf011cff4b7f",
        "498dfcabd92e8acedc281e85af1cb4e3e31c7dc394a1ca20e173cb72516491588d96a19ad4a683518973dcc180",
    ),
    (
        4,
        "436f756e742d34",
        "56d890e5accaaf011cff4b79",
        "583bd32bc67a5994bb8ceaca813d369bca7b2a42408cddef5e22f880b631215a09fc0012bc69fccaa251c0246d",
    ),
    (
        255,
        "436f756e742d323535",
        "56d890e5accaaf011cff4b82",
        "7175db9717964058640a3a11fb9007941a5d1757fda1a6935c805c21af32505bf106deefec4a49ac38d71c9e0a",
    ),
)


class HPKEContext:
    def __init__(self, key: bytes, base_nonce: bytes, max_seq: int = (1 << 96) - 1) -> None:
        self.aead = AESGCM(key)
        self.base_nonce = base_nonce
        self.seq = 0
        self.max_seq = max_seq

    def compute_nonce(self, seq: int) -> bytes:
        seq_bytes = seq.to_bytes(len(self.base_nonce), "big")
        return bytes(a ^ b for a, b in zip(self.base_nonce, seq_bytes))

    def seal(self, pt: bytes, aad: bytes) -> bytes:
        if self.seq > self.max_seq:
            raise OverflowError("RFC 9180 Sec 5.2 MessageLimitReachedError: sequence exhausted")
        nonce = self.compute_nonce(self.seq)
        self.seq += 1
        return self.aead.encrypt(nonce, pt, aad)


def main() -> None:
    ctx_kat = HPKEContext(RFC9180_A11_KEY, RFC9180_A11_BASE_NONCE)
    for seq, aad_hex, nonce_hex, ct_hex in RFC9180_A11_ENCRYPTIONS:
        nonce = ctx_kat.compute_nonce(seq)
        assert nonce == bytes.fromhex(nonce_hex), f"RFC 9180 seq={seq} nonce mismatch"
        ctx_kat.seq = seq
        ct = ctx_kat.seal(RFC9180_A11_PT, bytes.fromhex(aad_hex))
        assert ct == bytes.fromhex(ct_hex), f"RFC 9180 seq={seq} ciphertext mismatch"

    # Sequence wraparound guard test
    bounded = HPKEContext(RFC9180_A11_KEY, RFC9180_A11_BASE_NONCE, max_seq=1)
    c0 = bounded.seal(b"msg-0", b"aad")
    c1 = bounded.seal(b"msg-0", b"aad")
    assert c0 != c1
    exhausted = False
    try:
        bounded.seal(b"msg-2", b"aad")
    except OverflowError:
        exhausted = True
    assert exhausted, "Expected OverflowError on HPKE sequence exhaustion"
    print("C294 HPKE (RFC 9180 A.1.1 5/5 AEAD vectors + sequence wraparound guard): PASS")


if __name__ == "__main__":
    main()
