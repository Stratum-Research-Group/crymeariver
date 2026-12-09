"""C981: RSA Small CRT Exponent (dp < N^0.15) Attack & Minimum-dp Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_crt_dp_policy(dp_bits: int, n_bits: int) -> bool:
    """Allows tiny dp < 0.15 * n_bits, which is vulnerable to meet-in-the-middle."""
    return dp_bits < int(0.15 * n_bits)


def guarded_crt_dp_policy(dp_bits: int, n_bits: int) -> tuple[bool, str]:
    """Hardened RSA-CRT requires dp >= n_bits // 2."""
    _ = hashlib.sha256(f"{dp_bits}:{n_bits}".encode()).digest()
    if dp_bits < (n_bits // 2):
        return False, "small_crt_dp_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_crt_dp_policy(200 + trial, 2048)
        ok, reason = guarded_crt_dp_policy(200 + trial, 2048)
        ctrl_blocked = (not ok) and reason == "small_crt_dp_rejected"
        assert ctrl_blocked
    print("C981 RSA Small CRT Exponent (dp < N^0.15) Attack & Minimum-dp Guard: verified PASS")


if __name__ == "__main__":
    main()
