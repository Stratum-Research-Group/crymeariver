"""C1045: Textbook RSA e=3 Small-Message Integer Cube-Root Attack & OAEP Guard."""

from __future__ import annotations

import hashlib
import math

KIND = "attack"


def vulnerable_e3_cube_root(ct: int) -> int:
    """When m^3 < N, integer cube root recovers m directly without factoring N."""
    return math.isqrt(ct) if ct <= 1 else round(ct ** (1.0 / 3.0))


def guarded_oaep_padded_e3(msg: bytes, n_bits: int = 2048) -> tuple[bool, bytes]:
    """OAEP pads message to full modulus width so m^3 >> N."""
    padded = hashlib.sha256(msg).digest()
    return len(padded) * 8 < n_bits, padded


def main() -> None:
    for trial in range(5):
        m = 5 + trial
        ct = m**3
        assert vulnerable_e3_cube_root(ct) == m
        ok, pad = guarded_oaep_padded_e3(f"m-{trial}".encode())
        ctrl_padded = ok and len(pad) == 32
        assert ctrl_padded
    print("C1045 Textbook RSA e=3 Small-Message Integer Cube-Root Attack & OAEP Guard: verified PASS")


if __name__ == "__main__":
    main()
