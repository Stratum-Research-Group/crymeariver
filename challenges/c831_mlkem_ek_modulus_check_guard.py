#!/usr/bin/env python3
"""
C831 [MODEL]: ML-KEM (FIPS 203 Sec 7.2) Encapsulation-Key Modulus & Type Check Guard.
Verifies 12-bit coefficient canonicality (< q=3329) and exact ek length.
"""

KIND = "model"
Q = 3329


def verify_mlkem_ek_coeffs(coeffs: list[int], expected_len: int) -> bool:
    return len(coeffs) == expected_len and all(0 <= c < Q for c in coeffs)


def main() -> None:
    assert verify_mlkem_ek_coeffs([0, 100, 3328, 42], expected_len=4)
    assert not verify_mlkem_ek_coeffs([0, 100, 3329, 42], expected_len=4)
    assert not verify_mlkem_ek_coeffs([0, 100], expected_len=4)
    print("C831 ML-KEM FIPS 203 Sec 7.2 ek Modulus Check Guard: verified PASS")


if __name__ == "__main__":
    main()
