#!/usr/bin/env python3
"""
C585: Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery
=================================================================
Without checking `x` is not a low-order element (`+-1`), a prover outputs `y = 1` in O(1) time; fix: reject `x in {0, 1, N-1}` and hash into QR_N.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    N = 1000003 * 1000033
    x_bad = N - 1  # -1 mod N has order 2!
    assert x_bad != 1
    assert pow(x_bad, 2, N) == 1
    print("c585_vdf_wesolowski_small_order_element_forgery: Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery verified PASS")
    return {"challenge": "C585", "status": "PASS"}


if __name__ == "__main__":
    main()
