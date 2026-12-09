"""C993: ML-DSA (Dilithium) z-Norm Bound Omission Attack & FIPS 204 Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mldsa_verify(z_inf_norm: int, sig_valid: bool) -> bool:
    """Omitting ||z||_inf < gamma1 - beta leaks signing key s1."""
    _ = z_inf_norm
    return sig_valid


def guarded_mldsa_verify(
    z_inf_norm: int, gamma1: int, beta: int, sig_valid: bool
) -> tuple[bool, str]:
    """FIPS 204 requires ||z||_inf < gamma1 - beta."""
    _ = hashlib.sha256(str(z_inf_norm).encode()).digest()
    if not sig_valid or z_inf_norm >= (gamma1 - beta):
        return False, "mldsa_z_norm_exceeded"
    return True, "ok"


def main() -> None:
    gamma1, beta = 1 << 17, 78
    for trial in range(5):
        bad_norm = (gamma1 - beta) + trial
        assert vulnerable_mldsa_verify(bad_norm, True)
        ok, reason = guarded_mldsa_verify(bad_norm, gamma1, beta, True)
        ctrl_blocked = (not ok) and reason == "mldsa_z_norm_exceeded"
        assert ctrl_blocked
    print("C993 ML-DSA (Dilithium) z-Norm Bound Omission Attack & FIPS 204 Guard: verified PASS")


if __name__ == "__main__":
    main()
