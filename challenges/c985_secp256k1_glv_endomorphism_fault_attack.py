"""C985: SECP256K1 GLV Endomorphism Scalar-Fault Attack & Dual-Check Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_glv_recombine(k1: int, k2: int, lam: int, n: int, fault_k2: bool) -> int:
    """Faulting k2=0 during GLV scalar mult leaks k1 directly."""
    eff_k2 = 0 if fault_k2 else k2
    return (k1 + eff_k2 * lam) % n


def guarded_glv_verify(k: int, k1: int, k2: int, lam: int, n: int) -> tuple[bool, str]:
    """Hardened GLV verifies (k1 + k2 * lam) % n == k before returning point."""
    _ = hashlib.sha256(str(k).encode()).digest()
    if (k1 + k2 * lam) % n != k:
        return False, "glv_scalar_fault_detected"
    return True, "ok"


def main() -> None:
    n = 1000003
    lam = 12345
    for trial in range(5):
        k1, k2 = 10 + trial, 20 + trial
        k = (k1 + k2 * lam) % n
        assert vulnerable_glv_recombine(k1, k2, lam, n, fault_k2=True) == k1
        ok, reason = guarded_glv_verify(k, k1, 0, lam, n)
        ctrl_blocked = (not ok) and reason == "glv_scalar_fault_detected"
        assert ctrl_blocked
    print("C985 SECP256K1 GLV Endomorphism Scalar-Fault Attack & Dual-Check Guard: verified PASS")


if __name__ == "__main__":
    main()
