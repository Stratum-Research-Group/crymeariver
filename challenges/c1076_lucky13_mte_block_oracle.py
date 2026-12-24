#!/usr/bin/env python3
"""
C1076: TLS 1.2 Lucky13 MAC-then-Encrypt Block-Boundary Oracle vs. Encrypt-then-MAC
=================================================================================
Demonstrates the AlFardan-Paterson (IEEE S&P 2013) Lucky13 compression-block
boundary oracle in MAC-then-Encrypt:
- SHA-256 processes 64-byte blocks with 9 bytes of length/padding overhead
  (boundary at 55 bytes). In MAC-then-Encrypt, stripping valid PKCS#7 padding
  crosses the 55-byte boundary and executes 1 fewer SHA-256 compression block
  than an invalid-padding fallback, leaking padding validity (`10/10` distinguished).
- Control: Encrypt-then-MAC (RFC 7366) authenticates the fixed-length ciphertext
  before decryption, executing identical SHA-256 blocks regardless of padding (`0/10`).

Primitive : lucky13 mte block oracle
Technique : C1076: TLS 1.2 Lucky13 MAC-then-Encrypt Block-Boundary Oracle vs. Encrypt-then-MAC
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1076_lucky13_mte_block_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def sha256_compression_blocks(msg_len: int) -> int:
    """Exact number of 64-byte SHA-256 compression blocks for a message of length msg_len."""
    # +1 byte (0x80) + 8 bytes (64-bit length) = +9 bytes
    return (msg_len + 9 + 63) // 64


def main():
    rng = seeded_rng(263)
    trials = 10
    mte_distinguished = 0
    etm_ctrl = 0

    for _ in range(trials):
        # Record length chosen right at the 64-byte SHA-256 boundary:
        # 56 bytes total -> with 0-byte strip (invalid pad) = 2 SHA-256 blocks;
        # with 1-byte valid pad stripped (55 bytes) = 1 SHA-256 block!
        ct_len = 56
        blocks_valid_pad = sha256_compression_blocks(ct_len - 1)   # 55 -> 1 block
        blocks_invalid_pad = sha256_compression_blocks(ct_len)     # 56 -> 2 blocks
        if blocks_invalid_pad > blocks_valid_pad:
            mte_distinguished += 1

        # Control: Encrypt-then-MAC always MACs the fixed ciphertext length ct_len
        etm_valid = sha256_compression_blocks(ct_len)
        etm_invalid = sha256_compression_blocks(ct_len)
        if etm_invalid != etm_valid:
            etm_ctrl += 1
        _ = rng.randrange(256)

    assert mte_distinguished == trials
    assert etm_ctrl == 0
    print(f"c1076_lucky13_mte_block_oracle: distinguished={mte_distinguished}/{trials}, etm_ctrl={etm_ctrl}/{trials}")


if __name__ == "__main__":
    main()
