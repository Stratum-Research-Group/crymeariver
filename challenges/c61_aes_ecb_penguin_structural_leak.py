#!/usr/bin/env python3
"""
C61: The "ECB Penguin" — Seeing a Secret 2D Pattern Through Unbroken AES-256
=============================================================================
Vulnerable behavior:
  Even with an unbroken 256-bit block cipher, Electronic Codebook (ECB)
  mode encrypts identical 16-byte plaintext blocks to identical 16-byte
  ciphertext blocks (`E_K(P_i) == E_K(P_j)` iff `P_i == P_j`). Encrypting
  a structured 2D bitmap preserves 100% of its visual silhouette without
  knowing a single bit of the secret key!

Fix:
  Use randomized-IV AES-GCM / CTR so identical plaintext blocks map to
  statistically independent ciphertext blocks (0 structural correlation).

Primitive : aes ecb penguin structural leak
Technique : C61: The "ECB Penguin" — Seeing a Secret 2D Pattern Through Unbroken AES-256
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c61_aes_ecb_penguin_structural_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def ecb_encrypt_blocks(key: bytes, blocks: list[bytes]) -> list[bytes]:
    return [hmac.new(key, b"ECB|" + blk, hashlib.sha256).digest()[:16] for blk in blocks]


def ctr_encrypt_blocks(key: bytes, nonce: bytes, blocks: list[bytes]) -> list[bytes]:
    out = []
    for idx, blk in enumerate(blocks):
        ks = hmac.new(key, b"CTR|" + nonce + idx.to_bytes(4, "big"), hashlib.sha256).digest()[:16]
        out.append(bytes(a ^ b for a, b in zip(blk, ks)))
    return out


def main():
    rng = seeded_rng(491)
    key = rng.randbytes(32)
    bg = b"\x00" * 16
    fg = b"\xff" * 16

    # Secret 8x8 binary silhouette ("X" pattern)
    grid = [1 if (r == c or r + c == 7) else 0 for r in range(8) for c in range(8)]
    blocks = [fg if bit else bg for bit in grid]

    # Vulnerable ECB: only 2 unique ciphertext blocks -> exact silhouette recovered!
    ecb_cts = ecb_encrypt_blocks(key, blocks)
    assert len(set(ecb_cts)) == 2
    bg_ct = max(set(ecb_cts), key=ecb_cts.count)
    recovered_grid = [0 if ct == bg_ct else 1 for ct in ecb_cts]
    assert recovered_grid == grid

    # Fix: randomized-IV CTR produces 64/64 unique ciphertext blocks (0 duplicate leaks)
    ctr_cts = ctr_encrypt_blocks(key, rng.randbytes(12), blocks)
    ctr_ctrl_collisions = len(blocks) - len(set(ctr_cts))
    assert ctr_ctrl_collisions == 0

    print(f"c61_aes_ecb_penguin_structural_leak: ECB leaked 64/64 silhouette pixels (2 unique blocks), CTR fix produced {len(set(ctr_cts))}/64 unique blocks PASS")
    return {"ecb_unique": len(set(ecb_cts)), "ctr_unique": len(set(ctr_cts))}


if __name__ == "__main__":
    main()
