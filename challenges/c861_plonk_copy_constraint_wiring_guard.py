"""C861: PlonK copy-constraint grand-product permutation argument over GF(p).

Verifies that a PlonK witness assignment (a, b, c) satisfies a copy-constraint
permutation sigma via the grand-product polynomial Z(X) over GF(65537), and
rejects a tampered wire that breaks copy-constraint wiring.
"""

from __future__ import annotations

import hashlib

KIND = "model"

P = 65537
OMEGA = 3  # primitive root mod 65537


def _fiat_shamir_challenges(witness: tuple[list[int], list[int], list[int]]) -> tuple[int, int]:
    h = hashlib.sha256(repr(witness).encode()).digest()
    beta = (int.from_bytes(h[:16], "big") % (P - 1)) + 1
    gamma = (int.from_bytes(h[16:], "big") % (P - 1)) + 1
    return beta, gamma


def plonk_grand_product_ok(
    a: list[int],
    b: list[int],
    c: list[int],
    sigma: list[int],
) -> bool:
    """Compute PlonK copy-constraint grand product Z(omega^n) mod P."""
    n = len(a)
    if len(b) != n or len(c) != n or len(sigma) != 3 * n:
        return False
    if sorted(sigma) != list(range(3 * n)):
        return False

    beta, gamma = _fiat_shamir_challenges((a, b, c))
    wires = a + b + c
    z = 1
    for idx, val in enumerate(wires):
        num = (val + beta * (idx + 1) + gamma) % P
        den = (val + beta * (sigma[idx] + 1) + gamma) % P
        if den == 0:
            return False
        z = (z * num * pow(den, P - 2, P)) % P
    return z == 1


def main() -> None:
    # 4-gate witness where a[0]==b[1], b[0]==c[2], etc.
    a = [11, 22, 33, 44]
    b = [55, 11, 66, 77]
    c = [88, 99, 55, 44]
    # Permutation encoding cycles: (0, 5), (4, 10), (3, 11)
    sigma = list(range(12))
    sigma[0], sigma[5] = sigma[5], sigma[0]
    sigma[4], sigma[10] = sigma[10], sigma[4]
    sigma[3], sigma[11] = sigma[11], sigma[3]

    assert plonk_grand_product_ok(a, b, c, sigma)

    # Negative control: break copy constraint a[0] == b[1]
    bad_b = list(b)
    bad_b[1] = 12
    assert not plonk_grand_product_ok(a, bad_b, c, sigma)


if __name__ == "__main__":
    main()
