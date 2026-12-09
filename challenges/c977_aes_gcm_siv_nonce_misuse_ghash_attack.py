"""C977: AES-GCM-SIV Nonce-Misuse GHASH Subkey-Recovery Attack & Unique-Nonce Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_gcm_nonce_reuse(t1: int, t2: int, d1: int, d2: int, p: int) -> int:
    """Reusing nonce leaks GHASH subkey H = (t1 - t2) * (d1 - d2)^{-1} mod p."""
    return ((t1 - t2) * pow((d1 - d2) % p, -1, p)) % p


def guarded_unique_nonce_check(nonce: bytes, seen_nonces: set[bytes]) -> tuple[bool, str]:
    """Hardened AEAD rejects any repeated nonce."""
    _ = hashlib.sha256(nonce).digest()
    if nonce in seen_nonces:
        return False, "nonce_reuse_rejected"
    seen_nonces.add(nonce)
    return True, "ok"


def main() -> None:
    p = 1000003
    seen: set[bytes] = set()
    for trial in range(5):
        h_secret = 42 + trial
        d1, d2 = 10, 25
        t1, t2 = (d1 * h_secret) % p, (d2 * h_secret) % p
        assert vulnerable_gcm_nonce_reuse(t1, t2, d1, d2, p) == h_secret
        n = f"n-{trial}".encode()
        ok1, _ = guarded_unique_nonce_check(n, seen)
        ok2, reason2 = guarded_unique_nonce_check(n, seen)
        ctrl_blocked = ok1 and (not ok2) and reason2 == "nonce_reuse_rejected"
        assert ctrl_blocked
    print("C977 AES-GCM-SIV Nonce-Misuse GHASH Subkey-Recovery Attack & Unique-Nonce Guard: verified PASS")


if __name__ == "__main__":
    main()
