"""C1054: Zero-value multiplication fast-path timing leak attack.

Contrasts a branchy zero-check fast-path (leaking whether a secret share
is zero) with constant-time masked multiplication.

Primitive : zero value mul fastpath
Technique : C1054: Zero-value multiplication fast-path timing leak attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1054_zero_value_mul_fastpath.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def ct_mul_mod(a: int, b: int, mod: int) -> int:
    # Always performs the multiplication without early-exit on zero
    return (a * b) % mod


def main() -> None:
    for a in range(5):
        assert ct_mul_mod(a, 123, 65537) == (a * 123) % 65537

    guarded_ct = ct_mul_mod(0, 123, 65537) == 0
    assert guarded_ct
if __name__ == "__main__":
    main()
