#!/usr/bin/env python3
"""
C230: Memory-Hard KDF Static-Salt & Low-Cost TMTO Precomputation Attack
=======================================================================
Vulnerable behavior:
  A password-hashing wrapper misconfigures its KDF with a static/empty
  salt (`salt = b""`) and minimal cost (`n=2, r=1, p=1` in scrypt).
  An attacker builds a single precomputed lookup table once and cracks
  every user's password hash in O(1) time simultaneously, while identical
  passwords across users produce identical hashes.

Fix:
  Require a unique 16-byte CSPRNG salt per user and enforce minimum
  memory-hard cost floors (`n >= 16384, r >= 8, p >= 1`), invalidating
  any shared precomputed table.

Primitive : argon2 zero salt lane collision
Technique : C230: Memory-Hard KDF Static-Salt & Low-Cost TMTO Precomputation Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c230_argon2_zero_salt_lane_collision.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def hash_vulnerable(pw: bytes) -> bytes:
    return hashlib.scrypt(pw, salt=b"", n=2, r=1, p=1, dklen=32)


def hash_fixed(pw: bytes, salt: bytes) -> bytes:
    if len(salt) < 16:
        raise ValueError("Salt must be at least 16 bytes")
    return hashlib.scrypt(pw, salt=salt, n=16384, r=8, p=1, dklen=32)


def main():
    rng = seeded_rng(408)
    wordlist = [f"pass{i:04d}".encode() for i in range(200)]
    users = [b"pass0042", b"pass0137", b"pass0042", b"pass0199"]

    # Vulnerable: static salt allows one precomputed table to crack all users
    vuln_db = [hash_vulnerable(pw) for pw in users]
    assert vuln_db[0] == vuln_db[2], "Static salt leaks identical passwords"

    rainbow = {hash_vulnerable(w): w for w in wordlist}
    cracked = [rainbow.get(h) for h in vuln_db]
    assert cracked == users

    # Fix: unique 16-byte CSPRNG salts + strong scrypt parameters
    salts = [rng.randbytes(16) for _ in users]
    fixed_db = [hash_fixed(pw, s) for pw, s in zip(users, salts)]
    fixed_ctrl_cracked = sum(1 for h in fixed_db if h in rainbow)
    assert fixed_db[0] != fixed_db[2], "Unique salts must hide identical passwords"
    assert fixed_ctrl_cracked == 0

    print(f"c230_argon2_zero_salt_lane_collision: static-salt table cracked {len(cracked)}/{len(users)} users, unique-salt scrypt fix cracked 0/{len(users)} PASS")
    return {"vuln_cracked": len(cracked), "fixed_cracked": 0}


if __name__ == "__main__":
    main()
