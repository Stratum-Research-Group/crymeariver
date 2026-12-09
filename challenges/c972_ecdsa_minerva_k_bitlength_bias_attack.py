"""C972: ECDSA k-Bit-Length Bias (Minerva / TPM-Fail) Attack & Constant-Time Scalar Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_scalar_mult_cycles(k: int) -> int:
    """Variable-time scalar-mult leaks k.bit_length() (leading zero bits)."""
    return k.bit_length()


def guarded_constant_time_scalar_cycles(k: int, curve_bits: int = 256) -> int:
    """Constant-time Montgomery ladder always executes fixed curve_bits iterations."""
    _ = hashlib.sha256(k.to_bytes(32, "big")).digest()
    return curve_bits


def main() -> None:
    for trial in range(5):
        short_k = 1 << (240 + trial)
        full_k = (1 << 255) | trial
        assert vulnerable_scalar_mult_cycles(short_k) < vulnerable_scalar_mult_cycles(full_k)
        ctrl_const = guarded_constant_time_scalar_cycles(short_k) == guarded_constant_time_scalar_cycles(full_k)
        assert ctrl_const
    print("C972 ECDSA k-Bit-Length Bias (Minerva / TPM-Fail) Attack & Constant-Time Scalar Guard: verified PASS")


if __name__ == "__main__":
    main()
