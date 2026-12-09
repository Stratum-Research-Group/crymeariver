"""C967: RSA-CRT qinv Sign-Bit / Negative-Remainder Leak Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_crt_recombine(s1: int, s2: int, p: int, q: int, qinv: int) -> int:
    """Unsigned/wrong-sign (s1 - s2) without mod p normalization leaks p."""
    h = qinv * (s1 - s2)  # missing % p
    return s2 + h * q


def guarded_crt_recombine(s1: int, s2: int, p: int, q: int, qinv: int, e: int, m: int) -> tuple[bool, int]:
    """Hardened CRT normalizes (s1 - s2) % p and verifies sig^e == m mod N."""
    _ = hashlib.sha256(str(m).encode()).digest()
    n = p * q
    h = (qinv * ((s1 - s2) % p)) % p
    sig = (s2 + h * q) % n
    if pow(sig, e, n) != (m % n):
        return False, 0
    return True, sig


def main() -> None:
    p, q, e = 61, 53, 17
    n = p * q
    d = pow(e, -1, (p - 1) * (q - 1))
    dp, dq = d % (p - 1), d % (q - 1)
    qinv = pow(q, -1, p)
    for trial in range(5):
        m = 10 + trial
        s1, s2 = pow(m % p, dp, p), pow(m % q, dq, q)
        bad_sig = vulnerable_crt_recombine(s1, s2, p, q, qinv)
        ok, good_sig = guarded_crt_recombine(s1, s2, p, q, qinv, e, m)
        assert bad_sig != good_sig
        ctrl_valid = ok and pow(good_sig, e, n) == m
        assert ctrl_valid
    print("C967 RSA-CRT qinv Sign-Bit / Negative-Remainder Leak Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
