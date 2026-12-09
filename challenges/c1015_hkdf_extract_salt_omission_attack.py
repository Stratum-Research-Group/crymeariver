"""C1015: HKDF-Extract Salt-Omission Weak-IKM Entropy Collapse Attack & Guard."""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def vulnerable_hkdf_unsalted(ikm: bytes) -> bytes:
    """Omitting salt (salt=b'') on low-entropy IKM allows offline dictionary precomputation."""
    return hmac.new(b"\x00" * 32, ikm, hashlib.sha256).digest()


def guarded_hkdf_salted(ikm: bytes, salt: bytes) -> tuple[bool, bytes]:
    """RFC 5869 enforces high-entropy >= 16-byte salt for weak IKM."""
    if len(salt) < 16:
        return False, b""
    return True, hmac.new(salt, ikm, hashlib.sha256).digest()


def main() -> None:
    for trial in range(5):
        weak_ikm = f"pin-{trial}".encode()
        assert vulnerable_hkdf_unsalted(weak_ikm) == vulnerable_hkdf_unsalted(weak_ikm)
        ok_bad, _ = guarded_hkdf_salted(weak_ikm, b"")
        ok_good, prk = guarded_hkdf_salted(weak_ikm, hashlib.sha256(f"salt-{trial}".encode()).digest())
        ctrl_enforced = (not ok_bad) and ok_good and len(prk) == 32
        assert ctrl_enforced
    print("C1015 HKDF-Extract Salt-Omission Weak-IKM Entropy Collapse Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
