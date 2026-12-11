#!/usr/bin/env python3
"""
C683: CRIME / BREACH Compression-Length Side-Channel Oracle
===========================================================
Demonstrates the Rizzo-Duong CRIME / Gluck-Harris-Prado BREACH attack on
compress-then-encrypt stream ciphers:
- Compressing `b"cookie=SECRET_" + token + b"; guess=cookie=SECRET_" + guess`
  with `zlib` before length-preserving encryption (AES-CTR / ChaCha20) yields
  a strictly shorter ciphertext whenever `guess` extends the true `token`
  prefix, recovering the full secret token byte-by-byte (`10/10` recovered).
- Control: Disabling compression (encrypting raw uncompressed bytes) yields
  identical ciphertext lengths for every guess (`0/10` recovered).
"""

KIND = "model"
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

ALPHABET = "ABCDEF0123456789"


def oracle_compressed_len(secret: str, guess: str) -> int:
    payload = f"cookie=TOKEN:{secret}; ref=TOKEN:{guess}".encode()
    return len(zlib.compress(payload, level=9))


def oracle_uncompressed_len(secret: str, guess: str) -> int:
    payload = f"cookie=TOKEN:{secret}; ref=TOKEN:{guess}".encode()
    return len(payload)


def recover_token(oracle_fn, length: int) -> str:
    known = ""
    for _ in range(length):
        best_ch = None
        best_len = 1 << 30
        lengths = []
        for ch in ALPHABET:
            ln = oracle_fn(known + ch)
            lengths.append((ln, ch))
            if ln < best_len:
                best_len = ln
                best_ch = ch
        # If all guesses have identical length, oracle leaked nothing
        if len({ln for ln, _ in lengths}) == 1:
            return ""
        known += best_ch or ""
    return known


def main():
    rng = seeded_rng(294)
    trials = 10
    recovered_crime = 0
    recovered_nocomp = 0

    for _ in range(trials):
        secret = "".join(rng.choice(ALPHABET) for _ in range(6))
        if recover_token(lambda g, s=secret: oracle_compressed_len(s, g), 6) == secret:
            recovered_crime += 1
        if recover_token(lambda g, s=secret: oracle_uncompressed_len(s, g), 6) == secret:
            recovered_nocomp += 1

    assert recovered_crime == trials
    assert recovered_nocomp == 0
    print(f"c683_crime_breach_compression_oracle: recovered={recovered_crime}/{trials}, no_compression_ctrl={recovered_nocomp}/{trials}")


if __name__ == "__main__":
    main()
