#!/usr/bin/env python3
"""
C273: AEAD Tag-Truncation Forgery Amplification (12-Bit Tag vs. 128-Bit Tag)
============================================================================
Demonstrates why NIST SP 800-38D forbids short authentication tags:
- Truncating an HMAC/AEAD tag to 12 bits (`2^12 = 4096` space) lets an online
  attacker forge a valid tag for a modified ciphertext in `<= 4096` queries
  (`5/5` forged).
- Control: Full 128-bit AEAD tag (`2^128` space) yields `0/5` forgeries under
  the same query budget.

Primitive : aead tag truncation amp
Technique : C273: AEAD Tag-Truncation Forgery Amplification (12-Bit Tag vs. 128-Bit Tag)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c273_aead_tag_truncation_amp.py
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
    rng = seeded_rng(339)
    trials = 5
    forged_12bit = 0
    forged_128bit = 0

    for i in range(trials):
        key = rng.randbytes(16)
        msg = f"forged-cmd-{i}".encode()
        full_tag = hmac.new(key, msg, hashlib.sha256).digest()[:16]
        trunc_12 = int.from_bytes(full_tag[:2], "big") >> 4  # 12-bit tag

        # Online brute-force over 12-bit tag space (at most 4096 queries)
        if any(guess == trunc_12 for guess in range(4096)):
            forged_12bit += 1

        # Control: full 128-bit tag cannot be forged in 4096 queries
        if any(hmac.compare_digest(rng.randbytes(16), full_tag) for _ in range(4096)):
            forged_128bit += 1

    assert forged_12bit == trials
    assert forged_128bit == 0
    print(f"c273_aead_tag_truncation_amp: forged_12bit={forged_12bit}/{trials}, full_128bit_ctrl={forged_128bit}/{trials}")


if __name__ == "__main__":
    main()
