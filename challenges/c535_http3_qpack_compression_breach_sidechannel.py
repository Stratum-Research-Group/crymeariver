#!/usr/bin/env python3
"""
C535: HTTP/3 QPACK / DEFLATE Compression Length Oracle (CRIME/BREACH Class)
===========================================================================
Across 5 seeds, uses `zlib.compress` to distinguish matching vs non-matching
secret CSRF tokens by compressed length delta (5/5), contrasted with
never-index / constant-length padding negative control (0/5).
Seeds: [535, 536, 537, 538, 539].
"""

import hashlib
import zlib

KIND = "attack"
SEEDS = (535, 536, 537, 538, 539)


def main() -> None:
    oracle_leaks = 0
    padded_ctrl_leaks = 0

    for seed in SEEDS:
        tok = hashlib.sha256(f"csrf-{seed}".encode()).hexdigest()[:12]
        secret = f"csrf={tok}".encode()
        len_hit = len(zlib.compress(secret + b" " + secret))
        len_miss = len(zlib.compress(secret + b" csrf=000000000000"))
        if len_hit < len_miss:
            oracle_leaks += 1

        # Negative control: fixed-block padding hides compressed length delta
        pad_hit = ((len_hit + 63) // 64) * 64
        pad_miss = ((len_miss + 63) // 64) * 64
        if pad_hit < pad_miss:
            padded_ctrl_leaks += 1

    assert oracle_leaks == len(SEEDS)
    assert padded_ctrl_leaks == 0
    print(f"c535_http3_qpack_compression_oracle: leaks={oracle_leaks}/5, padded_ctrl={padded_ctrl_leaks}/5 PASS")


if __name__ == "__main__":
    main()
