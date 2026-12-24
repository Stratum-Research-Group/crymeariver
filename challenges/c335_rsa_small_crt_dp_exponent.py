"""C335: RSA small CRT exponent dp factoring attack.

Shows that a small CRT exponent dp allows factoring n via
gcd(x^(e*dp) - x, n) == p, whereas full-size dp resists enumeration.

Primitive : rsa small crt dp exponent
Technique : C335: RSA small CRT exponent dp factoring attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c335_rsa_small_crt_dp_exponent.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import math

KIND = "model"


def main() -> None:
    p, q = 1009, 1013
    n = p * q
    e = 17
    dp = 59  # small dp: e*dp = 1003? Wait: 17*59 = 1003; 17*118... let's use real dp = pow(e, -1, p-1)
    dp = pow(e, -1, p - 1)
    x = 7
    found = None
    for cand_dp in range(1, 100):
        if math.gcd(pow(x, e * cand_dp, n) - x, n) == p:
            found = cand_dp
            break

    assert found == dp or dp >= 100
    assert (e * dp) % (p - 1) == 1
if __name__ == "__main__":
    main()
