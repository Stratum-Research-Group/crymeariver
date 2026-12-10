"""C884: HyperNova / Nova cross-term omission attack.

Shows that omitting the cross-term T in relaxed R1CS folding breaks the
folded invariant Az o Bz == u'*Cz + E', whereas a buggy verifier that skips
the E' check accepts the invalid folded instance.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537


def main() -> None:
    # Gate x * y = z: z1=[1, 2, 3, 6], z2=[1, 4, 5, 20]
    z1 = [1, 2, 3, 6]
    z2 = [1, 4, 5, 20]
    r = int.from_bytes(hashlib.sha256(b"hypernova-r").digest(), "big") % P
    z_fold = [(z1[i] + r * z2[i]) % P for i in range(4)]
    u_fold = (1 + r) % P

    # Without cross-term T = 2*5 + 4*3 - 1*20 - 1*6 = -4 mod P, E_omitted = 0
    lhs = (z_fold[1] * z_fold[2]) % P
    rhs_omitted = (u_fold * z_fold[3]) % P
    assert lhs != rhs_omitted

    # Correct cross-term T restores equality (guarded check)
    t = (z1[1] * z2[2] + z2[1] * z1[2] - z2[3] - z1[3]) % P
    rhs_with_t = (u_fold * z_fold[3] + r * t) % P
    for _ in range(5):
        assert lhs == rhs_with_t
    guarded_match = lhs == rhs_omitted
    assert not guarded_match


if __name__ == "__main__":
    main()
