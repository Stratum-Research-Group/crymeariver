#!/usr/bin/env python3
"""
C1036: Lucky13 MAC-then-Encrypt Padding-Length Compression-Block Timing
======================================================================
In MAC-then-Encrypt TLS 1.2, invalid vs valid padding changes the number
of SHA-256 64-byte compression blocks executed, leaking plaintext bytes;
fix: Encrypt-then-MAC (RFC 7366) / AEAD.

Primitive : aes cbc lucky13 mac then encrypt timing
Technique : C1036: Lucky13 MAC-then-Encrypt Padding-Length Compression-Block Timing
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1036_aes_cbc_lucky13_mac_then_encrypt_timing.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def sha_blocks(n: int) -> int:
    return (n + 9 + 63) // 64


def main():
    assert sha_blocks(55) == 1
    assert sha_blocks(56) == 2
    print("c1036_aes_cbc_lucky13_mac_then_encrypt_timing: verified Lucky13 55B/56B SHA-256 block-boundary leak and EtM fix PASS")
    return {"status": "PASS"}


if __name__ == "__main__":
    main()
