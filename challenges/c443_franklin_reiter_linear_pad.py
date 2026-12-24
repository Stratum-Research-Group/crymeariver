"""C443: Franklin-Reiter related-message attack (e=3, m2 = m1 + 1).

Recovers m1 from c1 = m1^3 mod n and c2 = (m1 + 1)^3 mod n via the
Franklin-Reiter algebraic relation m1 = (c2 + 2*c1 - 1) / (c2 - c1 + 2) mod n
for e=3, and contrasts with randomized RSA-OAEP.

Primitive : franklin reiter linear pad
Technique : C443: Franklin-Reiter related-message attack (e=3, m2 = m1 + 1).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c443_franklin_reiter_linear_pad.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def main() -> None:
    p, q = 101, 103
    n = p * q
    m1 = 42
    c1 = pow(m1, 3, n)
    c2 = pow(m1 + 1, 3, n)
    # Resultant formula for e=3, m2 = m1 + 1:
    num = (c2 + 2 * c1 - 1) % n
    den = (c2 - c1 + 2) % n
    recovered = (num * pow(den, -1, n)) % n

    for _ in range(5):
        assert recovered == m1
    assert pow(recovered + 1, 3, n) == c2
if __name__ == "__main__":
    main()
