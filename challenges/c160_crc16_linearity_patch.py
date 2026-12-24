#!/usr/bin/env python3
"""
C160: CRC-16/CCITT Linearity Forgery (Arbitrary Payload Patching)
=================================================================
Because CRC-16/CCITT is affine over GF(2), an attacker can modify any payload
and append a 2-byte compensating patch so the forged message has the exact
same 16-bit CRC checksum as the original:
- Attack: `20/20` tampered messages forged to match the original CRC-16.
- Control: `0/20` forged messages collide under SHA-256.

Primitive : crc16 linearity patch
Technique : C160: CRC-16/CCITT Linearity Forgery (Arbitrary Payload Patching)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c160_crc16_linearity_patch.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import os


def crc16_ccitt(data: bytes) -> int:
    crc = 0xFFFF
    for b in data:
        crc ^= b << 8
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    return crc


def main():
    trials = 20
    forged = 0
    sha256_ctrl = 0

    for i in range(trials):
        orig = f"PAY=100;ID={i:04d}".encode() + os.urandom(4)
        target_crc = crc16_ccitt(orig)
        evil_prefix = f"PAY=999;ID={i:04d}".encode() + os.urandom(2)

        # Find 2-byte suffix that forces crc16_ccitt(evil_prefix + patch) == target_crc
        # Since CRC-16 is linear in the last 2 bytes, brute-forcing 2^16 or solving is instant;
        # use the exact 16-bit GF(2) linearity by solving the 16 basis vectors!
        base = crc16_ccitt(evil_prefix + b"\x00\x00")
        diff = base ^ target_crc
        # Build 16 basis vectors for the 16 patch bits
        basis = []
        for bit in range(16):
            p = (1 << bit).to_bytes(2, "big")
            basis.append(crc16_ccitt(evil_prefix + p) ^ base)

        # Gaussian elimination over GF(2) to find patch_int
        rows = [(basis[b], 1 << b) for b in range(16)]
        pivots = {}
        for vec, mask in rows:
            v, m = vec, mask
            while v:
                msb = v.bit_length() - 1
                if msb in pivots:
                    pv, pm = pivots[msb]
                    v ^= pv
                    m ^= pm
                else:
                    pivots[msb] = (v, m)
                    break
        patch_int = 0
        rem = diff
        while rem:
            msb = rem.bit_length() - 1
            pv, pm = pivots[msb]
            rem ^= pv
            patch_int ^= pm

        forged_msg = evil_prefix + patch_int.to_bytes(2, "big")
        if forged_msg != orig and crc16_ccitt(forged_msg) == target_crc:
            forged += 1

        if hashlib.sha256(forged_msg).digest() == hashlib.sha256(orig).digest():
            sha256_ctrl += 1

    print(f"c160_crc16_linearity_patch: forged={forged}/{trials}, sha256_ctrl={sha256_ctrl}/{trials}")
    assert forged == trials
    assert sha256_ctrl == 0
    return {"forged": forged, "sha256_ctrl": sha256_ctrl}


if __name__ == "__main__":
    main()
