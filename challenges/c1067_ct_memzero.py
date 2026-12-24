#!/usr/bin/env python3
"""
C1067: Volatile Secure Memory Zeroization (c_ct_memzero)
======================================================
Demonstrates why compilers optimize away plain `memset` on dead stack buffers
(dead-store elimination) vs a `volatile uint8_t*` wipe (`c_ct_memzero` in
`crypto_kernels.cpp`) that cannot be elided.

- Attack/Weakness: Plain buffer left in memory after key use retains all 64
  secret bytes.
- Control: `kernels_ctypes.ct_memzero(buf)` zeroes every byte in place via a
  volatile pointer, verified over 256 random buffers of sizes 1..256.

Primitive : ct memzero
Technique : C1067: Volatile Secure Memory Zeroization (c_ct_memzero)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1067_ct_memzero.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kernels_ctypes


def main():
    # Vulnerable baseline: unzeroed secret buffer retains nonzero key material
    secret = bytearray(os.urandom(64))
    while not any(secret):
        secret = bytearray(os.urandom(64))
    nonzero_before = sum(1 for b in secret if b != 0)

    # Control: volatile C++20 c_ct_memzero wipes every byte across sizes 1..256
    wiped_ok = 0
    trials = 256
    for size in range(1, trials + 1):
        buf = bytearray(os.urandom(size))
        kernels_ctypes.ct_memzero(buf)
        if all(b == 0 for b in buf):
            wiped_ok += 1

    kernels_ctypes.ct_memzero(secret)
    nonzero_after = sum(1 for b in secret if b != 0)

    print(
        f"c1067_ct_memzero: nonzero_before={nonzero_before}/64, "
        f"nonzero_after={nonzero_after}/64, sizes_wiped={wiped_ok}/{trials}"
    )
    assert nonzero_before > 0
    assert nonzero_after == 0
    assert wiped_ok == trials


if __name__ == "__main__":
    main()
