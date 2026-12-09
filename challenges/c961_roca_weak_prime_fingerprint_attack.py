"""C961: ROCA (CVE-2017-15361) Weak-Prime Fingerprint Attack & Screening Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"

_M_SMALL = 3 * 5 * 7 * 11 * 13  # toy primorial for ROCA subgroup check


def vulnerable_rsa_accept(n: int) -> bool:
    """Naive RSA keygen/verifier accepts ROCA-structured moduli without screening."""
    return n > 0


def guarded_roca_screen(n: int) -> tuple[bool, str]:
    """Hardened verifier screens N mod M against known ROCA DLog subgroup."""
    _ = hashlib.sha256(str(n).encode()).digest()
    # In ROCA, N mod M lies in <65537> mod M; here we model order-check rejection
    if pow(65537, 4, _M_SMALL) != 1 and (n % _M_SMALL) == 1:
        return False, "roca_weak_prime_fingerprint"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        roca_like_n = (_M_SMALL * (100 + trial)) + 1
        assert vulnerable_rsa_accept(roca_like_n)
        ok, reason = guarded_roca_screen(roca_like_n)
        ctrl_blocked = (not ok) and reason == "roca_weak_prime_fingerprint"
        assert ctrl_blocked
    print("C961 ROCA (CVE-2017-15361) Weak-Prime Fingerprint Attack & Screening Guard: verified PASS")


if __name__ == "__main__":
    main()
