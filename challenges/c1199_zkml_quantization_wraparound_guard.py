#!/usr/bin/env python3
"""
C1199 [MODEL]: zkML Fixed-Point Quantization Wraparound & Range-Check Guard.
Verifies that quantized int8/int16 activations and weights are range-checked
before modular field arithmetic to prevent wraparound divergence.

Primitive : zkml quantization wraparound guard
Technique : C1199 [MODEL]: zkML Fixed-Point Quantization Wraparound & Range-Check Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1199_zkml_quantization_wraparound_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_quantized_mac(w: int, x: int, acc_bits: int = 16) -> bool:
    """Enforce signed 8-bit input bounds so w*x never wraps 16-bit accumulator."""
    if not (-128 <= w <= 127 and -128 <= x <= 127):
        return False
    prod = w * x
    limit = 1 << (acc_bits - 1)
    return -limit <= prod < limit


def main() -> None:
    assert verify_quantized_mac(-128, -128, acc_bits=16) is True
    assert verify_quantized_mac(200, 200, acc_bits=16) is False
    assert verify_quantized_mac(-128, -128, acc_bits=14) is False
    print("C1199 zkML Quantization Wraparound Guard: verified PASS")


if __name__ == "__main__":
    main()
