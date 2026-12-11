#!/usr/bin/env python3
"""
C700: CRIME / BREACH — Decrypting AES-256-GCM Traffic Using ONLY Ciphertext Length
==================================================================================
Vulnerable behavior:
  Even when transport encryption uses unbreakable AES-256-GCM, applying
  DEFLATE/zlib compression to `secret_cookie || attacker_controlled_input`
  before encryption leaks the secret byte-by-byte: whenever the attacker's
  guessed prefix matches the secret cookie, LZ77 back-referencing compresses
  the ciphertext to a strictly shorter byte length!

Fix:
  Disable compression on secret-bearing responses (or pad compressed
  ciphertexts to fixed block-aligned buckets) so length reveals nothing.
"""

KIND = "model"
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def compressed_ct_len_vulnerable(secret_header: bytes, guess: bytes) -> int:
    # AES-GCM preserves plaintext length (+ 16B tag); compression before encryption leaks match!
    payload = secret_header + b"&q=" + guess
    return len(zlib.compress(payload, level=9)) + 16


def compressed_ct_len_fixed(secret_header: bytes, guess: bytes) -> int:
    # Fix: no compression before encryption (constant length for equal-length guesses)
    payload = secret_header + b"&q=" + guess
    return len(payload) + 16


def main():
    secret = b"session=K9X2"
    alphabet = b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    known = b"session="

    # Attack: recover the 4-char secret token byte-by-byte using ONLY ciphertext length!
    for _ in range(4):
        best_c = None
        best_len = 10**9
        for c in alphabet:
            cand = known + bytes([c])
            # Classic BREACH Huffman-alignment probe with distinct non-matching tails
            clen = sum(
                compressed_ct_len_vulnerable(secret + b";path=/", cand + bytes([0x21 + k, 0x22 + k, 0x23 + k]))
                for k in range(6)
            )
            if clen < best_len:
                best_len = clen
                best_c = c
        known += bytes([best_c])

    assert known == secret, f"Expected {secret!r}, recovered {known!r}"

    # Fix: without compression, all 1-byte guesses produce identical ciphertext length
    lens_fixed = {compressed_ct_len_fixed(secret, b"session=" + bytes([c])) for c in alphabet}
    assert len(lens_fixed) == 1

    print(f"c985_crime_breach_compression_oracle_secret_recovery: CRIME/BREACH recovered {known.decode()!r} via ciphertext length alone, no-compress fix leaks 0 PASS")
    return {"recovered": known.decode(), "fixed_distinct_lens": len(lens_fixed)}


if __name__ == "__main__":
    main()
