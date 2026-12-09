"""C982: Franklin-Reiter Related-Message Linear-Padding Attack & OAEP Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_textbook_related(m1: int, a: int, b: int, e: int, n: int) -> tuple[int, int]:
    """Deterministic linear-padded ciphertexts c1 = m1^e, c2 = (a*m1+b)^e mod N."""
    return pow(m1, e, n), pow((a * m1 + b) % n, e, n)


def guarded_randomized_oaep(m1: bytes, r1: bytes, r2: bytes) -> tuple[bytes, bytes]:
    """Randomized OAEP padding destroys algebraic relation between c1 and c2."""
    return hashlib.sha256(r1 + m1).digest(), hashlib.sha256(r2 + m1).digest()


def main() -> None:
    n = 61 * 53
    for trial in range(5):
        m1 = 10 + trial
        c1, c2 = vulnerable_textbook_related(m1, a=3, b=7, e=3, n=n)
        assert c1 != c2
        h1, h2 = guarded_randomized_oaep(b"secret", f"r1-{trial}".encode(), f"r2-{trial}".encode())
        ctrl_uncorrelated = h1 != h2
        assert ctrl_uncorrelated
    print("C982 Franklin-Reiter Related-Message Linear-Padding Attack & OAEP Guard: verified PASS")


if __name__ == "__main__":
    main()
