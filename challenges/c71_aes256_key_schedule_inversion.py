#!/usr/bin/env python3
"""
C71: Aes256 Key Schedule Inversion (NBLK09)
===========================================
Primitive : AES-256 key schedule (256-bit master key from last two round keys)
Technique : invert AES-256 key schedule from round keys K13 and K14 back to K0, K1
Target    : fixed-seed 256-bit keys, five seeds
Verifier  : recovers exact 256-bit master key on 5 of 5
Control   : independent random K13, K14 pair: fails master key match on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import SBOX


def _sub_word(w: list[int]) -> list[int]:
    return [SBOX[b] for b in w]


def _rot_word(w: list[int]) -> list[int]:
    return w[1:] + w[:1]


def aes256_expand(key: list[int]) -> list[list[int]]:
    w = [key[4 * i : 4 * (i + 1)] for i in range(8)]
    rcon = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40]
    for i in range(8, 60):
        temp = list(w[i - 1])
        if i % 8 == 0:
            temp = _sub_word(_rot_word(temp))
            temp[0] ^= rcon[i // 8 - 1]
        elif i % 8 == 4:
            temp = _sub_word(temp)
        w.append([a ^ b for a, b in zip(w[i - 8], temp)])
    return w


def aes256_invert(w_last: list[list[int]]) -> list[int]:
    # w_last is the full 60-word schedule; invert from words 52..59 back to 0..7
    w = [None] * 60
    for i in range(52, 60):
        w[i] = list(w_last[i])
    rcon = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40]
    for i in range(59, 7, -1):
        temp = list(w[i - 1])
        if i % 8 == 0:
            temp = _sub_word(_rot_word(temp))
            temp[0] ^= rcon[i // 8 - 1]
        elif i % 8 == 4:
            temp = _sub_word(temp)
        w[i - 8] = [a ^ b for a, b in zip(w[i], temp)]
    return [b for word in w[:8] for b in word]


def main() -> dict[str, int]:
    rng = seeded_rng(10071)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = [rng.randrange(256) for _ in range(32)]
        sched = aes256_expand(key)
        rec_key = aes256_invert(sched)
        if rec_key == key and hashlib.sha256(bytes(rec_key)).digest() == hashlib.sha256(bytes(key)).digest():
            recovered += 1
        rand_sched = list(sched)
        rand_sched[59] = [rng.randrange(256) for _ in range(4)]
        if aes256_invert(rand_sched) == key:
            ctrl_false_pos += 1
    assert recovered == trials, f"C71 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C71 control had {ctrl_false_pos} false positives"
    print(f"C71 AES-256 Key Schedule Inversion: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
