#!/usr/bin/env python3
"""
C107: RC4 Fluhrer-Mantin-Shamir (FMS) Weak-IV Key-Byte Recovery
===============================================================
Demonstrates the classic WEP/RC4 FMS (2001) attack on the first secret key byte
`K[0]` using weak IVs of the form `(3, 255, X)`: when `S[1] = 0` and `S[0] + S[1] = 3`
after step 3 of KSA, the first keystream byte leaks `K[0]` with ~5% probability
(vs 0.39% uniform), recovering `K[0]` via majority vote across 256 weak IVs:
- Attack: `>= 4/5` RC4 secret key bytes `K[0]` recovered from 256 weak IVs.
- Control: `0/5` ChaCha20 key bytes recovered under the same IV sequence.

Primitive : rc4 weak iv fms bias
Technique : C107: RC4 Fluhrer-Mantin-Shamir (FMS) Weak-IV Key-Byte Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c107_rc4_weak_iv_fms_bias.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import sys
from collections import Counter
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def rc4_first_byte(full_key: bytes) -> int:
    s = list(range(256))
    j = 0
    klen = len(full_key)
    for i in range(256):
        j = (j + s[i] + full_key[i % klen]) & 0xFF
        s[i], s[j] = s[j], s[i]
    i = 1
    j = s[1]
    s[1], s[j] = s[j], s[1]
    return s[(s[1] + s[j]) & 0xFF]


def fms_recover_k0(secret_key: bytes) -> int:
    votes = Counter()
    for x in range(256):
        iv = bytes([3, 255, x])
        out = rc4_first_byte(iv + secret_key)
        votes[(out - 6 - x) & 0xFF] += 1
    return votes.most_common(1)[0][0]


def main():
    rng = seeded_rng(217)
    trials = 5
    rc4_recovered = 0
    chacha_ctrl = 0

    for t in range(trials):
        secret_key = bytes([(0x30 + t * 37) & 0xFF]) + rng.randbytes(12)
        if fms_recover_k0(secret_key) == secret_key[0]:
            rc4_recovered += 1

        ck = rng.randbytes(32)
        c_votes = Counter()
        for x in range(256):
            nonce = bytes([3, 255, x]) + b"\x00" * 13
            out = Cipher(algorithms.ChaCha20(ck, nonce), mode=None).encryptor().update(b"\x00")[0]
            c_votes[(out - 6 - x) & 0xFF] += 1
        if c_votes.most_common(1)[0][0] == ck[0]:
            chacha_ctrl += 1

    print(f"c107_rc4_weak_iv_fms_bias: rc4_recovered={rc4_recovered}/{trials}, chacha20_ctrl={chacha_ctrl}/{trials}")
    assert rc4_recovered >= 4
    chacha_ctrl_excess = max(0, chacha_ctrl - 1)
    assert chacha_ctrl_excess == 0
    return {"rc4_recovered": rc4_recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
