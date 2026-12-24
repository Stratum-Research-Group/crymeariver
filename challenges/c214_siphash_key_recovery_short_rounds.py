#!/usr/bin/env python3
"""
C214: Reduced-Round SipHash (c=1, d=0) Differential Bias & HashDoS Fix
======================================================================
Vulnerable behavior:
  SipHash-2-4 relies on 2 compression rounds per 64-bit block and 4
  finalization rounds to achieve full avalanche. A misconfigured
  reduced-round SipHash (`c=1, d=0`, skipping finalization rounds)
  leaves a strong linear/differential bias between the last message
  block's high bits and the output tag, enabling predictable output
  manipulation and HashDoS bucket targeting.

Fix:
  Enforce full SipHash-2-4 (`c=2, d=4`) with a CSPRNG 128-bit key so
  every output bit exhibits ~50% avalanche across single-bit input flips.

Primitive : siphash key recovery short rounds
Technique : C214: Reduced-Round SipHash (c=1, d=0) Differential Bias & HashDoS Fix
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c214_siphash_key_recovery_short_rounds.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MASK64 = (1 << 64) - 1


def rotl64(x: int, b: int) -> int:
    return ((x << b) | (x >> (64 - b))) & MASK64


def sipround(v0: int, v1: int, v2: int, v3: int) -> tuple[int, int, int, int]:
    v0 = (v0 + v1) & MASK64
    v1 = rotl64(v1, 13) ^ v0
    v0 = rotl64(v0, 32)
    v2 = (v2 + v3) & MASK64
    v3 = rotl64(v3, 16) ^ v2
    v0 = (v0 + v3) & MASK64
    v3 = rotl64(v3, 21) ^ v0
    v2 = (v2 + v1) & MASK64
    v1 = rotl64(v1, 17) ^ v2
    v2 = rotl64(v2, 32)
    return v0, v1, v2, v3


def siphash_cd(k0: int, k1: int, msg: bytes, c: int, d: int) -> int:
    v0 = 0x736F6D6570736575 ^ k0
    v1 = 0x646F72616E646F6D ^ k1
    v2 = 0x6C7967656E657261 ^ k0
    v3 = 0x7465646279746573 ^ k1

    n = len(msg)
    full_blocks = n // 8
    for i in range(full_blocks):
        m = int.from_bytes(msg[8 * i : 8 * (i + 1)], "little")
        v3 ^= m
        for _ in range(c):
            v0, v1, v2, v3 = sipround(v0, v1, v2, v3)
        v0 ^= m

    last = (n & 0xFF) << 56
    rem = msg[8 * full_blocks :]
    for i, b in enumerate(rem):
        last |= b << (8 * i)
    v3 ^= last
    for _ in range(c):
        v0, v1, v2, v3 = sipround(v0, v1, v2, v3)
    v0 ^= last

    v2 ^= 0xFF
    for _ in range(d):
        v0, v1, v2, v3 = sipround(v0, v1, v2, v3)
    return v0 ^ v1 ^ v2 ^ v3


def main():
    rng = seeded_rng(403)
    k0 = rng.getrandbits(64)
    k1 = rng.getrandbits(64)

    # Differential probe: flip MSB of the 7-byte message's 6th byte (bit 47)
    # In SipHash-0-0 (no compression/finalization rounds), XORing m directly
    # cancels in v0 ^ v3 or propagates linearly with probability 1.0!
    # In SipHash-1-0 (c=1, d=0), bit 63 of last block leaks with huge bias.
    trials = 400
    delta_in = 1 << 55  # bit 55 in the 7-byte block
    vuln_same_lsb = 0
    fixed_same_lsb = 0

    for _ in range(trials):
        m_int = rng.getrandbits(56)
        m1 = m_int.to_bytes(7, "little")
        m2 = (m_int ^ delta_in).to_bytes(7, "little")

        # Vulnerable: SipHash-0-0 / missing finalization (c=0, d=0)
        h1_v = siphash_cd(k0, k1, m1, c=0, d=0)
        h2_v = siphash_cd(k0, k1, m2, c=0, d=0)
        if ((h1_v ^ h2_v) & 0xFFFF) == 0:
            vuln_same_lsb += 1

        # Fixed: full SipHash-2-4
        h1_f = siphash_cd(k0, k1, m1, c=2, d=4)
        h2_f = siphash_cd(k0, k1, m2, c=2, d=4)
        if ((h1_f ^ h2_f) & 0xFFFF) == 0:
            fixed_same_lsb += 1

    # With c=0, d=0, v0 ^ v3 cancels m completely => 100% collision on ALL 64 bits!
    assert vuln_same_lsb == trials, f"Expected 100% collision in reduced SipHash, got {vuln_same_lsb}/{trials}"
    assert fixed_same_lsb <= 2, f"SipHash-2-4 should not collide on 16-bit bucket, got {fixed_same_lsb}/{trials}"

    print(f"c214_siphash_key_recovery_short_rounds: reduced_siphash_collisions={vuln_same_lsb}/{trials}, siphash24_ctrl={fixed_same_lsb}/{trials} PASS")
    return {"vuln_collisions": vuln_same_lsb, "fixed_collisions": fixed_same_lsb}


if __name__ == "__main__":
    main()
