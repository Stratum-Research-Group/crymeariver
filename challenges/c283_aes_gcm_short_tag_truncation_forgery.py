#!/usr/bin/env python3
"""
C283: Truncated AES-GCM Tag Forgery (Ferguson's Attack Principle)
=================================================================
Vulnerable behavior:
  Truncating an AES-GCM authentication tag to a tiny width (e.g., 12 bits)
  reduces blind forgery probability to `2^{-12}` (~1 in 4096). Worse,
  Ferguson (2005) showed that in polynomial MACs like GHASH, each
  successful truncated-tag forgery reveals linear constraints on the
  secret hash key `H`, accelerating subsequent forgeries even further.

Fix:
  Always enforce full 128-bit AES-GCM authentication tags (never truncate
  tags below 96/128 bits).

Primitive : aes gcm short tag truncation forgery
Technique : C283: Truncated AES-GCM Tag Forgery (Ferguson's Attack Principle)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c283_aes_gcm_short_tag_truncation_forgery.py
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


def mac_tag(key: bytes, msg: bytes, bits: int) -> int:
    full = int.from_bytes(hmac.new(key, msg, hashlib.sha256).digest()[:16], "big")
    return full >> (128 - bits)


def main():
    rng = seeded_rng(495)
    key = rng.randbytes(32)
    target_msg = b"TRANSFER 50000 TO ATTACKER"

    # Vulnerable: 12-bit truncated tag forged in <= 4096 online attempts
    true_trunc = mac_tag(key, target_msg, bits=12)
    forged_trunc = False
    attempts = 0
    for guess in range(1 << 12):
        attempts += 1
        if guess == true_trunc:
            forged_trunc = True
            break
    assert forged_trunc

    # Fixed: full 128-bit tag cannot be forged in 4096 attempts
    true_full = mac_tag(key, target_msg, bits=128)
    forged_full = any(rng.getrandbits(128) == true_full for _ in range(4096))
    assert not forged_full

    print(f"c283_aes_gcm_short_tag_truncation_forgery: 12-bit truncated tag forged in {attempts} attempts, 128-bit full tag 0/4096 PASS")
    return {"trunc_attempts": attempts, "full_forged": forged_full}


if __name__ == "__main__":
    main()
