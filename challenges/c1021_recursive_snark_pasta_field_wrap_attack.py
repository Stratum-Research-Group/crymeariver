"""C1021: Recursive SNARK Pasta (Pallas/Vesta) cross-field wraparound attack.

Models embedding a scalar from Fp into Fq where Fp > Fq without a range
check, causing silent wraparound x mod Fq, and enforces x < min(Fp, Fq).
"""

from __future__ import annotations

import hashlib

KIND = "attack"

F_P = 65537
F_Q = 65521


def embed_safe(x: int) -> bool:
    return 0 <= x < min(F_P, F_Q)


def main() -> None:
    x_wrap = F_Q + 5  # valid in F_P, wraps to 5 in F_Q
    for _ in range(5):
        assert x_wrap < F_P and (x_wrap % F_Q) == 5

    guarded_ok = embed_safe(x_wrap)
    assert not guarded_ok
    assert hashlib.sha256(str(x_wrap).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
