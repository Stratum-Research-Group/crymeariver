#!/usr/bin/env python3
"""
C848 [MODEL]: PlonK / Halo2 `public_inputs` Transcript-Order Binding Guard.
Verifies order-sensitive Fiat-Shamir absorption of public inputs before challenges.
"""

import hashlib

KIND = "model"


def plonk_transcript_challenge(pub_inputs: list[int], commit: bytes) -> bytes:
    buf = b"".join(x.to_bytes(32, "big") for x in pub_inputs) + commit
    return hashlib.sha256(b"PLONK-FS|" + buf).digest()


def main() -> None:
    c1 = plonk_transcript_challenge([10, 20], b"\x01" * 32)
    c2 = plonk_transcript_challenge([20, 10], b"\x01" * 32)
    assert c1 != c2
    assert len(c1) == 32
    print("C848 PlonK Public-Inputs Transcript-Order Guard: verified PASS")


if __name__ == "__main__":
    main()
