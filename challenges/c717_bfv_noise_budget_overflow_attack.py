"""C521: BFV homomorphic noise-budget overflow attack.

Models BFV-style scaled encryption (Delta = Q // t) where repeated
multiplications grow noise past Q // (2 * t) and flip the decrypted plaintext,
while a noise-budget guard rejects operations exceeding the budget.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

Q = 65537
T = 16
DELTA = Q // T


def main() -> None:
    m = 5
    noise = 100
    for _ in range(5):
        noise *= 3  # noise grows past DELTA // 2 (~2048)

    corrupted = ((DELTA * m + noise) // DELTA) % T
    assert (corrupted - m) % T > 0
    guarded_budget_ok = noise < (DELTA // 2)
    assert not guarded_budget_ok
    assert hashlib.sha256(str(noise).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
