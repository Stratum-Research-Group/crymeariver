"""C1049: AES-CBC IV/Ciphertext Bit-Flipping Malleability Attack & EtM Guard."""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def vulnerable_cbc_flip(iv: bytes, flip_mask: bytes) -> bytes:
    """Flipping bits in IV flips identical bits in decrypted first plaintext block."""
    return bytes(a ^ b for a, b in zip(iv, flip_mask, strict=True))


def guarded_etm_verify(key: bytes, iv: bytes, ct: bytes, tag: bytes) -> tuple[bool, str]:
    """Encrypt-then-MAC (HMAC-SHA256 over iv || ct) rejects any bit-flipping."""
    expected = hmac.new(key, iv + ct, hashlib.sha256).digest()
    if not hmac.compare_digest(expected, tag):
        return False, "etm_mac_verification_failed"
    return True, "ok"


def main() -> None:
    key = b"etm-hmac-key-32b"
    for trial in range(5):
        iv = f"iv-block-{trial}".ljust(16, "0").encode()
        ct = b"ciphertext-16-bb"
        tag = hmac.new(key, iv + ct, hashlib.sha256).digest()
        flipped_iv = vulnerable_cbc_flip(iv, b"\x01" + b"\x00" * 15)
        assert flipped_iv != iv
        ok, reason = guarded_etm_verify(key, flipped_iv, ct, tag)
        ctrl_blocked = (not ok) and reason == "etm_mac_verification_failed"
        assert ctrl_blocked
    print("C1049 AES-CBC IV/Ciphertext Bit-Flipping Malleability Attack & EtM Guard: verified PASS")


if __name__ == "__main__":
    main()
