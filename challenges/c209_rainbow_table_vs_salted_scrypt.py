#!/usr/bin/env python3
"""
C209: Unsalted Fast-Hash Rainbow-Table Precomputation vs. Salted Memory-Hard scrypt
===================================================================================
Demonstrates why unsalted fast password hashes (SHA-256) collapse under
precomputed lookup/rainbow tables:
- A single precomputed table over a 4-digit PIN/password dictionary cracks
  `20/20` unsalted SHA-256 digests in O(1) lookup time.
- Control: Per-user 128-bit random salt + memory-hard `hashlib.scrypt`
  invalidates the precomputed table completely (`0/20` cracked).

Primitive : rainbow table vs salted scrypt
Technique : C209: Unsalted Fast-Hash Rainbow-Table Precomputation vs. Salted Memory-Hard scrypt
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c209_rainbow_table_vs_salted_scrypt.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(304)
    # Precompute unsalted SHA-256 rainbow/lookup table for 4-digit PINs (0000..9999)
    rainbow = {hashlib.sha256(f"{i:04d}".encode()).digest(): f"{i:04d}" for i in range(10000)}

    trials = 20
    cracked_unsalted = 0
    cracked_salted_scrypt = 0

    for _ in range(trials):
        pw = f"{rng.randrange(10000):04d}"
        h_unsalted = hashlib.sha256(pw.encode()).digest()
        if rainbow.get(h_unsalted) == pw:
            cracked_unsalted += 1

        # Control: per-user 128-bit salt + memory-hard scrypt
        salt = rng.randbytes(16)
        h_scrypt = hashlib.scrypt(pw.encode(), salt=salt, n=1024, r=8, p=1, dklen=32)
        if rainbow.get(h_scrypt) == pw:
            cracked_salted_scrypt += 1

    assert cracked_unsalted == trials
    assert cracked_salted_scrypt == 0
    print(f"c209_rainbow_table_vs_salted_scrypt: cracked_unsalted={cracked_unsalted}/{trials}, salted_scrypt_ctrl={cracked_salted_scrypt}/{trials}")


if __name__ == "__main__":
    main()
