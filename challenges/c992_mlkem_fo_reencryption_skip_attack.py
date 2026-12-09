"""C992: ML-KEM (Kyber) FO Re-Encryption Skip CCA-Oracle Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mlkem_decaps(ct: bytes, m_prime: bytes) -> bytes:
    """Skipping FO re-encryption check returns K' even for malformed ciphertexts."""
    _ = ct
    return hashlib.sha256(m_prime).digest()


def guarded_mlkem_decaps(
    ct: bytes, expected_ct: bytes, m_prime: bytes, implicit_rej_z: bytes
) -> tuple[bool, bytes]:
    """FIPS 203 FO transform returns implicit-rejection key H(z || ct) on ct != ct'."""
    if ct != expected_ct:
        return False, hashlib.sha256(implicit_rej_z + ct).digest()
    return True, hashlib.sha256(m_prime).digest()


def main() -> None:
    for trial in range(5):
        ct_good = f"ct-{trial}".encode()
        ct_evil = f"evil-{trial}".encode()
        m_p = b"\x11" * 32
        assert vulnerable_mlkem_decaps(ct_evil, m_p) == hashlib.sha256(m_p).digest()
        ok, k_rej = guarded_mlkem_decaps(ct_evil, ct_good, m_p, b"\x99" * 32)
        ctrl_rejected = (not ok) and k_rej != hashlib.sha256(m_p).digest()
        assert ctrl_rejected
    print("C992 ML-KEM (Kyber) FO Re-Encryption Skip CCA-Oracle Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
