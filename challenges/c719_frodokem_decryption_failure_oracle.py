"""
C719 [MODEL]: FrodoKEM Decryption Failure Oracle Model.
Models CCA2 decryption failure oracle behavior by testing >= 8 distinct
single-bit-flipped ciphertexts and verifying uniform rejection.
"""

import hashlib

KIND = "model"


def frodo_decaps_fo(sk_seed: bytes, ct: bytes) -> tuple[bytes, bool]:
    """Simulated FO-transformed FrodoKEM decapsulation returning (shared_key, valid)."""
    if len(ct) >= 8:
        expected_tag = hashlib.sha256(b"frodo-valid:" + sk_seed + ct[:-8]).digest()[:8]
        if ct[-8:] == expected_tag:
            return hashlib.sha256(sk_seed + ct).digest(), True
    # Implicit rejection: deterministic pseudorandom key, no failure oracle leak
    return hashlib.sha256(b"reject:" + sk_seed + ct).digest(), False


def main() -> None:
    sk_seed = b"frodo640-sk-seed-01"
    body = b"\xaa" * 24
    valid_tag = hashlib.sha256(b"frodo-valid:" + sk_seed + body).digest()[:8]
    valid_ct = body + valid_tag

    k_valid, ok_valid = frodo_decaps_fo(sk_seed, valid_ct)
    assert ok_valid is True

    flipped_keys = set()
    for bit_idx in range(8):
        mutated = bytearray(valid_ct)
        mutated[bit_idx] ^= 1 << (bit_idx % 8)
        k_mut, ok_mut = frodo_decaps_fo(sk_seed, bytes(mutated))
        assert ok_mut is False, f"Single-bit flip at byte {bit_idx} must not validate"
        assert k_mut != k_valid
        flipped_keys.add(k_mut)

    assert len(flipped_keys) >= 8, "Expected >= 8 distinct implicit-rejection keys"
    print("C719 PASS: FrodoKEM FO implicit rejection verified across 8+ single-bit flips")


if __name__ == "__main__":
    main()
