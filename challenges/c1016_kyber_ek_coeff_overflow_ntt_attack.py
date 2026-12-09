"""C1016: ML-KEM (Kyber) ek Coefficient >= q (3329) NTT Wrap-Around Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"

_KYBER_Q = 3329


def vulnerable_ek_decode(coeffs: list[int]) -> bool:
    """Naive ByteDecode_12 accepts coefficients >= q=3329, causing NTT wrap-around."""
    return all(0 <= c < 4096 for c in coeffs)


def guarded_ek_modulus_check(coeffs: list[int]) -> tuple[bool, str]:
    """FIPS 203 Sec 7.2 encapsulation key check rejects any coeff >= q=3329."""
    _ = hashlib.sha256(bytes(c & 0xFF for c in coeffs)).digest()
    if any(c < 0 or c >= _KYBER_Q for c in coeffs):
        return False, "mlkem_ek_coeff_ge_q_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        evil_coeffs = [100, _KYBER_Q + trial, 4095]
        assert vulnerable_ek_decode(evil_coeffs)
        ok, reason = guarded_ek_modulus_check(evil_coeffs)
        ctrl_blocked = (not ok) and reason == "mlkem_ek_coeff_ge_q_rejected"
        assert ctrl_blocked
    print("C1016 ML-KEM (Kyber) ek Coefficient >= q (3329) NTT Wrap-Around Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
