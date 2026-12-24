#!/usr/bin/env python3
"""
C4: Polybius Square Coordinate Substitution Automated Recovery
================================================================
Demonstrates that the classical 5x5 Polybius square (`A..Z` -> 2-digit grid
coordinates `11..55`) is a deterministic keyless encoding easily inverted
directly without any secret key:
- Attack: `20/20` Polybius ciphertexts decoded verbatim.
- Control: `0/20` ChaCha20 ciphertexts decode to valid Polybius plaintext.

Primitive : polybius square break
Technique : C4: Polybius Square Coordinate Substitution Automated Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c4_polybius_square_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

ALPHA25 = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
ENC_MAP = {ch: f"{i // 5 + 1}{i % 5 + 1}" for i, ch in enumerate(ALPHA25)}
DEC_MAP = {v: k for k, v in ENC_MAP.items()}


def polybius_enc(pt: str) -> str:
    return "".join(ENC_MAP[c] for c in pt.replace("J", "I"))


def polybius_dec(ct: str) -> str | None:
    if len(ct) % 2 != 0:
        return None
    out = []
    for i in range(0, len(ct), 2):
        pair = ct[i : i + 2]
        if pair not in DEC_MAP:
            return None
        out.append(DEC_MAP[pair])
    return "".join(out)


def main():
    trials = 20
    recovered = 0
    chacha_ctrl = 0

    for i in range(trials):
        pt = f"SECRETMESSAGE{ALPHA25[i]}CONFIDENTIAL"
        ct = polybius_enc(pt)
        if polybius_dec(ct) == pt:
            recovered += 1

        c_raw = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(pt.encode())
        c_digits = "".join(str((b % 5) + 1) for b in c_raw)
        if polybius_dec(c_digits) == pt:
            chacha_ctrl += 1

    print(f"c4_polybius_square_break: recovered={recovered}/{trials}, chacha20_ctrl={chacha_ctrl}/{trials}")
    assert recovered == trials
    assert chacha_ctrl == 0
    return {"recovered": recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
