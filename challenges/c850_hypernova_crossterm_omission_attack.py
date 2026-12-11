"""C605: HyperNova / Nova cross-term omission attack.

Shows across 5 seeded R1CS witness pairs that omitting the cross-term T in
relaxed R1CS folding breaks Az o Bz == u'*Cz + E', whereas including T
restores the invariant.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"

P = 65537


def main() -> None:
    rng = seeded_rng(884)
    for _ in range(5):
        x1, y1 = rng.randint(2, 100), rng.randint(2, 100)
        x2, y2 = rng.randint(2, 100), rng.randint(2, 100)
        z1 = [1, x1, y1, (x1 * y1) % P]
        z2 = [1, x2, y2, (x2 * y2) % P]
        r = (int.from_bytes(hashlib.sha256(f"{x1}:{y1}:{x2}:{y2}".encode()).digest(), "big") % (P - 1)) + 1
        z_fold = [(z1[i] + r * z2[i]) % P for i in range(4)]
        u_fold = (1 + r) % P

        lhs = (z_fold[1] * z_fold[2]) % P
        rhs_omitted = (u_fold * z_fold[3]) % P
        t = (z1[1] * z2[2] + z2[1] * z1[2] - z2[3] - z1[3]) % P
        rhs_with_t = (u_fold * z_fold[3] + r * t) % P
        assert lhs == rhs_with_t
        guarded_match = lhs == rhs_omitted
        assert not guarded_match


if __name__ == "__main__":
    main()
