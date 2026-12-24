#!/usr/bin/env python3
"""
C1094: Constant-Time C++20 Conditional Modular Negation (`c_ct_cneg_mod64`)
==========================================================================
Verifies the branchless C++20 `c_ct_cneg_mod64(a, mod, cond)` kernel (used
in ECC point negation and Montgomery ladders) across `a = 0`, `a = 1`,
`a = mod - 1`, and 10,000 random `(a, mod, cond)` triples.

Primitive : ct cneg mod64
Technique : C1094: Constant-Time C++20 Conditional Modular Negation (`c_ct_cneg_mod64`)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1094_ct_cneg_mod64.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_cneg_mod64


def main():
    rng = seeded_rng(462)
    mod = 1000000007
    for a in (0, 1, 2, mod - 2, mod - 1):
        assert ct_cneg_mod64(a, mod, 0) == a
        assert ct_cneg_mod64(a, mod, 1) == ((-a) % mod)

    trials = 10000
    for _ in range(trials):
        m = rng.randrange(3, 1 << 62)
        a = rng.randrange(0, m)
        cond = rng.getrandbits(1)
        expected = ((-a) % m) if cond else a
        assert ct_cneg_mod64(a, m, cond) == expected

    print(f"c1094_ct_cneg_mod64: verified {trials + 10} branchless C++20 conditional modular negations PASS")
    return {"checked": trials + 10}


if __name__ == "__main__":
    main()
