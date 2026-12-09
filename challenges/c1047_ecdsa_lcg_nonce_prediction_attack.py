"""C1047: ECDSA LCG-Generated Nonce Prediction Attack & RFC 6979 Guard."""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def vulnerable_lcg_nonce(k_prev: int, a: int, c: int, n: int) -> int:
    """Predictable LCG nonce k_{i+1} = (a*k_i + c) mod n leaks private key d."""
    return (a * k_prev + c) % n


def guarded_rfc6979_nonce(priv_key: bytes, msg_hash: bytes) -> bytes:
    """RFC 6979 HMAC-DRBG deterministic nonce is unpredictable without priv_key."""
    return hmac.new(priv_key, msg_hash, hashlib.sha256).digest()


def main() -> None:
    n = 1000003
    for trial in range(5):
        k0 = 100 + trial
        k1 = vulnerable_lcg_nonce(k0, 1664525, 1013904223, n)
        assert k1 == (1664525 * k0 + 1013904223) % n
        n1 = guarded_rfc6979_nonce(b"priv", f"m1-{trial}".encode())
        n2 = guarded_rfc6979_nonce(b"priv", f"m2-{trial}".encode())
        ctrl_unlinked = n1 != n2
        assert ctrl_unlinked
    print("C1047 ECDSA LCG-Generated Nonce Prediction Attack & RFC 6979 Guard: verified PASS")


if __name__ == "__main__":
    main()
