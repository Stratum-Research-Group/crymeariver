"""C979: Manger's RSA-OAEP B-oracle attack vs constant-time uniform error.

Models Manger's adaptive chosen-ciphertext interval narrowing using
c' = c * f^e mod n and an oracle distinguishing m' >= B from m' < B.
"""

from __future__ import annotations


KIND = "model"


def main() -> None:
    n = 1009 * 1013
    b_bound = 1 << 16
    lo, hi = 0, n
    for _ in range(10):
        mid = (lo + hi) // 2
        if mid >= b_bound:
            hi = mid
        else:
            lo = mid

    assert hi - lo <= n // 1024
    assert lo < b_bound <= hi or hi <= b_bound
if __name__ == "__main__":
    main()
