#!/usr/bin/env python3
"""C717 [MODEL]: SLH-DSA / SPHINCS+ Faulted WOTS+ Chain Forgery Guard."""

KIND = "model"

import hashlib


def wots_chain(x: bytes, steps: int) -> bytes:
    cur = x
    for _ in range(steps):
        cur = hashlib.sha256(cur).digest()
    return cur


def main():
    sk = b"\x01" * 32
    pk = wots_chain(sk, 15)
    sig_m10 = wots_chain(sk, 10)
    # Verify-after-sign detects a faulted chain length
    assert wots_chain(sig_m10, 5) == pk
    assert wots_chain(sig_m10, 4) != pk
    print("C717 SLH-DSA WOTS+ Fault: faulted chain length rejected PASS")


if __name__ == "__main__":
    main()
