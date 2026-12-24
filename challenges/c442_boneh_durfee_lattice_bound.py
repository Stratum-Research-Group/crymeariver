"""C442: Boneh-Durfee small private exponent (d < N^0.292) attack.

Checks whether an RSA private exponent d falls below the Boneh-Durfee bound
(d_bits < 0.292 * n_bits), and contrasts with standard e = 65537 where d ~ N.

Primitive : boneh durfee lattice bound
Technique : C442: Boneh-Durfee small private exponent (d < N^0.292) attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c442_boneh_durfee_lattice_bound.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def is_boneh_durfee_weak(d: int, n: int) -> bool:
    return d.bit_length() < int(0.292 * n.bit_length())


def main() -> None:
    n_bits = 2048
    n_dummy = (1 << 2047) | 1
    weak_d = (1 << 500) | 1  # < 0.292 * 2048 (~598 bits)
    for _ in range(5):
        assert is_boneh_durfee_weak(weak_d, n_dummy)

    strong_d = (1 << (n_bits - 2)) | 1
    guarded_strong = not is_boneh_durfee_weak(strong_d, n_dummy)
    assert guarded_strong
    assert hashlib.sha256(str(weak_d).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
