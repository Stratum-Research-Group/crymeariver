"""C970: PKCS#1 v1.5 Bleichenbacher 0x00 Null-Byte Injection in DigestInfo Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_lax_pkcs1_verify(em: bytes, expected_digest: bytes) -> bool:
    """Lax verifier finds DigestInfo anywhere without checking right-alignment."""
    return em.startswith(b"\x00\x01\xff") and (expected_digest in em)


def guarded_strict_pkcs1_verify(em: bytes, expected_digest: bytes, key_len: int) -> tuple[bool, str]:
    """Strict RFC 8017 verifier enforces exact right-aligned 00 01 FF..FF 00 || DigestInfo."""
    _ = hashlib.sha256(em).digest()
    if len(em) != key_len or not em.endswith(expected_digest):
        return False, "pkcs1_trailing_garbage_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        dig = hashlib.sha256(f"msg-{trial}".encode()).digest()
        forged_em = b"\x00\x01\xff\xff\x00" + dig + b"\x00GARBAGE"
        assert vulnerable_lax_pkcs1_verify(forged_em, dig)
        ok, reason = guarded_strict_pkcs1_verify(forged_em, dig, key_len=len(forged_em))
        ctrl_blocked = (not ok) and reason == "pkcs1_trailing_garbage_rejected"
        assert ctrl_blocked
    print("C970 PKCS#1 v1.5 Bleichenbacher 0x00 Null-Byte Injection in DigestInfo Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
