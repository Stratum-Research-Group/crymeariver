#!/usr/bin/env python3
"""C616 [MODEL]: Threshold EdDSA Abort-and-Bias Commitment Check."""

KIND = "model"

import hashlib


def verify_commitment(comm: bytes, r_share: bytes) -> bool:
    return comm == hashlib.sha256(r_share).digest()


def main():
    r = b"r-share-01"
    comm = hashlib.sha256(r).digest()
    assert verify_commitment(comm, r)
    assert not verify_commitment(comm, b"biased-r-share")
    print("C616 Threshold EdDSA: pre-committed R-share binding PASS")


if __name__ == "__main__":
    main()
