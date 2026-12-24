#!/usr/bin/env python3
"""
C195: Weak 16-Bit HMAC Key Exhaustive Search vs 256-Bit Key Control
===================================================================
Demonstrates why HMAC-SHA256 security depends on key entropy:
- A 16-bit key (65,536 possibilities) is recovered deterministically by offline
  brute-force against a single `(message, tag)` pair (`1/1` recovered).
- Control: A 256-bit CSPRNG key resists 256 random guesses (`0/256`).

Primitive : hmac short key bruteforce
Technique : C195: Weak 16-Bit HMAC Key Exhaustive Search vs 256-Bit Key Control
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c195_hmac_short_key_bruteforce.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import os


def main():
    msg = b"api:v1:transfer:100"

    # Vulnerable: 16-bit key
    weak_key = os.urandom(2)
    target_tag = hmac.new(weak_key, msg, hashlib.sha256).digest()

    recovered = None
    attempts = 0
    for k in range(65536):
        attempts += 1
        cand = k.to_bytes(2, "big")
        if hmac.compare_digest(hmac.new(cand, msg, hashlib.sha256).digest(), target_tag):
            recovered = cand
            break

    # Control: 256-bit key
    strong_key = os.urandom(32)
    strong_tag = hmac.new(strong_key, msg, hashlib.sha256).digest()
    strong_hits = 0
    for _ in range(256):
        if hmac.compare_digest(hmac.new(os.urandom(32), msg, hashlib.sha256).digest(), strong_tag):
            strong_hits += 1

    print(
        f"c195_hmac_short_key_bruteforce: weak16_recovered={int(recovered == weak_key)}/1 "
        f"(attempts={attempts}), strong256_hits={strong_hits}/256"
    )
    assert recovered == weak_key
    assert strong_hits == 0
    return {"recovered": recovered == weak_key, "attempts": attempts, "strong_hits": strong_hits}


if __name__ == "__main__":
    main()
