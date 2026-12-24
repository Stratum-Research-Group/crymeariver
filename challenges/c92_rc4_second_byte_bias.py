#!/usr/bin/env python3
"""
C92: RC4 Mantin-Shamir Second-Byte Zero Bias Attack
====================================================
Demonstrates the classic Mantin-Shamir (2001) RC4 keystream bias:
- The 2nd keystream byte `Z_2` equals `0x00` with probability `~2/256` instead
  of `1/256` across random keys.
- Encrypting the same secret byte `P_2` under `N = 20,000` independent random
  RC4 keys causes ciphertext byte `C_2 = P_2 ^ Z_2` to equal `P_2` twice as
  often as any other byte, recovering `P_2` via majority vote (`5/5` bytes).
- Control: ChaCha20 with `20,000` independent random keys exhibits no such
  bias (`0/5` expected; verified `< 2/5` / uniform).

Primitive : rc4 second byte bias
Technique : C92: RC4 Mantin-Shamir Second-Byte Zero Bias Attack
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c92_rc4_second_byte_bias.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
import sys
from collections import Counter
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def _randbytes(n: int, rng) -> bytes:
    return rng.randbytes(n) if rng is not None else os.urandom(n)


def rc4_second_byte(key: bytes) -> int:
    s = list(range(256))
    j = 0
    klen = len(key)
    for i in range(256):
        j = (j + s[i] + key[i % klen]) & 0xFF
        s[i], s[j] = s[j], s[i]
    # Generate 2 bytes: i=1, then i=2
    i = 1
    j = s[1]
    s[1], s[j] = s[j], s[1]
    i = 2
    j = (j + s[2]) & 0xFF
    s[2], s[j] = s[j], s[2]
    return s[(s[2] + s[j]) & 0xFF]


def main():
    rng = seeded_rng() if os.environ.get("CRYMEARIVER_SEED") else None
    trials = 5
    samples = 20000
    rc4_recovered = 0
    chacha_recovered = 0

    for t in range(trials):
        secret_byte = (0x41 + t * 17) & 0xFF

        # Attack on RC4: majority vote on C_2 recovers secret_byte
        counts = Counter()
        for _ in range(samples):
            z2 = rc4_second_byte(_randbytes(16, rng))
            counts[secret_byte ^ z2] += 1
        if counts.most_common(1)[0][0] == secret_byte:
            rc4_recovered += 1

        # Control on ChaCha20: uniform keystream byte
        c_counts = Counter()
        nonce = b"\x00" * 16
        for _ in range(samples):
            ks = Cipher(algorithms.ChaCha20(_randbytes(32, rng), nonce), mode=None).encryptor().update(b"\x00\x00")
            c_counts[secret_byte ^ ks[1]] += 1
        if c_counts.most_common(1)[0][0] == secret_byte:
            chacha_recovered += 1

    print(
        f"c92_rc4_second_byte_bias: rc4_recovered={rc4_recovered}/{trials} "
        f"(samples={samples}), chacha20_ctrl={chacha_recovered}/{trials}"
    )
    assert rc4_recovered == trials
    assert chacha_recovered <= 1
    return {"rc4_recovered": rc4_recovered, "chacha_recovered": chacha_recovered}


if __name__ == "__main__":
    main()
