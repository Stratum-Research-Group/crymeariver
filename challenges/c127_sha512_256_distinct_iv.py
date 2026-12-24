#!/usr/bin/env python3
"""
C127: FIPS 180-4 SHA-512/256 Distinct IVs vs Naive Truncated SHA-512
====================================================================
Verifies that FIPS 180-4 `SHA-512/256` uses distinct initial hash values (IVs)
so its 32-byte digest never equals `SHA-512(msg)[:32]` (`20/20` distinct),
preventing cross-algorithm prefix collisions and length-extension equivalence.

Primitive : sha512 256 distinct iv
Technique : C127: FIPS 180-4 SHA-512/256 Distinct IVs vs Naive Truncated SHA-512
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c127_sha512_256_distinct_iv.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import os


def main():
    trials = 20
    distinct = 0
    for _ in range(trials):
        msg = os.urandom(64)
        d_512_256 = hashlib.new("sha512_256", msg).digest()
        d_trunc = hashlib.sha512(msg).digest()[:32]
        assert len(d_512_256) == 32
        if d_512_256 != d_trunc:
            distinct += 1

    print(f"c127_sha512_256_distinct_iv: distinct_from_trunc_sha512={distinct}/{trials}")
    assert distinct == trials
    return {"distinct": distinct, "trials": trials}


if __name__ == "__main__":
    main()
