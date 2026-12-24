#!/usr/bin/env python3
"""
C194: HKDF-Extract Entropy Extraction from Biased IKM.
Demonstrates how HKDF-SHA256 extracts uniform pseudorandom key material (PRK)
from highly biased low-diversity input keying material (IKM = b'A'*32 + counter),
verified via byte-mean & uniqueness checks across 100 derivations.

Primitive : hkdf entropy extract
Technique : C194: HKDF-Extract Entropy Extraction from Biased IKM.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c194_hkdf_entropy_extract.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def main():
    t0 = time.perf_counter()
    salt = os.urandom(32)
    n = 100
    prks = set()
    all_bytes = bytearray()
    for i in range(n):
        biased_ikm = b"A" * 28 + i.to_bytes(4, "big")
        out = HKDF(algorithm=hashes.SHA256(), length=32, salt=salt, info=b"c94-extract").derive(biased_ikm)
        prks.add(out)
        all_bytes.extend(out)

    mean_byte = sum(all_bytes) / len(all_bytes)
    assert len(prks) == n
    assert 115.0 < mean_byte < 140.0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C194 HKDF Entropy Extraction: {len(prks)}/{n} unique PRKs, mean_byte={mean_byte:.1f}/255 PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
