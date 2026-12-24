#!/usr/bin/env python3
"""
C211: HMAC-SHA256 Long-Key (`len(K) > 64`) Equivalence to `SHA256(K)` (RFC 2104)
================================================================================
Demonstrates RFC 2104 key-hashing equivalence in HMAC-SHA256:
- Any key `K` longer than the 64-byte SHA-256 block size is hashed to
  `K' = SHA256(K)` before XORing with `ipad`/`opad`, so `HMAC(K, m)` is
  identically equal to `HMAC(SHA256(K), m)` (`20/20` equivalent key pairs).
- Control: Fixed 32-byte keys (`len(K) == 32 <= 64`) are NOT hashed first,
  so `HMAC(K, m) != HMAC(SHA256(K), m)` (`0/20` collisions).

Primitive : hmac long key equivalence
Technique : C211: HMAC-SHA256 Long-Key (`len(K) > 64`) Equivalence to `SHA256(K)` (RFC 2104)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c211_hmac_long_key_equivalence.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(384)
    trials = 20
    equiv_long = 0
    equiv_32b = 0

    for i in range(trials):
        msg = f"hmac-msg-{i}".encode()
        k_long = rng.randbytes(80)  # > 64-byte SHA-256 block size
        k_hashed = hashlib.sha256(k_long).digest()
        if hmac.compare_digest(
            hmac.new(k_long, msg, hashlib.sha256).digest(),
            hmac.new(k_hashed, msg, hashlib.sha256).digest(),
        ):
            equiv_long += 1

        # Control: 32-byte key (<= 64 bytes) is NOT equivalent to SHA256(k_32)
        k_32 = rng.randbytes(32)
        if hmac.compare_digest(
            hmac.new(k_32, msg, hashlib.sha256).digest(),
            hmac.new(hashlib.sha256(k_32).digest(), msg, hashlib.sha256).digest(),
        ):
            equiv_32b += 1

    assert equiv_long == trials
    assert equiv_32b == 0
    print(f"c211_hmac_long_key_equivalence: equiv_long={equiv_long}/{trials}, fixed_32b_ctrl={equiv_32b}/{trials}")


if __name__ == "__main__":
    main()
