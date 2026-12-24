#!/usr/bin/env python3
"""
C98: RC4 Mantin-Shamir Second-Byte Bias Distinguisher (P(Z_2=0) ~ 2/256)
=========================================================================
Vulnerable behavior:
  Mantin & Shamir (FSE 2001) proved that the second output byte `Z_2` of
  RC4 equals `0x00` with probability `~2/256` (double the uniform `1/256`)
  across random keys, allowing a statistical distinguisher in ~10,000 keys.

Fix:
  Deprecate RC4 (RFC 7465) and use ChaCha20 / AES-CTR where every output
  byte is uniformly distributed (`1/256`).

Primitive : rc4 fluhrer mantin shamir key bias
Technique : C98: RC4 Mantin-Shamir Second-Byte Bias Distinguisher (P(Z_2=0) ~ 2/256)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c98_rc4_fluhrer_mantin_shamir_key_bias.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def rc4_second_byte(key: bytes) -> int:
    S = list(range(256))
    j = 0
    klen = len(key)
    for i in range(256):
        j = (j + S[i] + key[i % klen]) & 0xFF
        S[i], S[j] = S[j], S[i]
    i = j = 0
    out = 0
    for _ in range(2):
        i = (i + 1) & 0xFF
        j = (j + S[i]) & 0xFF
        S[i], S[j] = S[j], S[i]
        out = S[(S[i] + S[j]) & 0xFF]
    return out


def main():
    rng = seeded_rng(479)
    n_keys = 12000
    rc4_zeros = sum(1 for _ in range(n_keys) if rc4_second_byte(rng.randbytes(16)) == 0)
    unif_zeros = sum(1 for _ in range(n_keys) if rng.randrange(256) == 0)

    # Expected: RC4 ~ 93.75 (2/256 * 12000), Uniform ~ 46.875 (1/256 * 12000)
    assert rc4_zeros > 70, f"Expected Mantin-Shamir bias >70, got {rc4_zeros}"
    assert rc4_zeros > unif_zeros * 1.4

    print(f"c98_rc4_fluhrer_mantin_shamir_key_bias: RC4 Z2==0 count={rc4_zeros}/{n_keys} (~2/256) vs uniform_ctrl={unif_zeros}/{n_keys} (~1/256) PASS")
    return {"rc4_zeros": rc4_zeros, "unif_zeros": unif_zeros}


if __name__ == "__main__":
    main()
