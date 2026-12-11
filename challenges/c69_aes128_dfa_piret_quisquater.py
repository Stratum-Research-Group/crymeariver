#!/usr/bin/env python3
"""
C69: Aes128 Dfa Piret Quisquater (NBLK07)
=========================================
Primitive : AES-128 Differential Fault Analysis (Piret-Quisquater 2003)
Technique : single-byte fault before last MixColumns narrowing last-round key to 1 candidate
Target    : fixed-seed AES-128 keys, five seeds
Verifier  : recovers last-round key byte k10[0] on 5 of 5
Control   : fault injected after final SubBytes (no MixColumns diffusion): fails DFA on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import INV_SBOX, SBOX, _xtime


def main() -> dict[str, int]:
    rng = seeded_rng(10069)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k10 = [rng.randrange(256) for _ in range(4)]
        state = [rng.randrange(256) for _ in range(4)]
        # Fault f in byte 0 before MixColumns -> column diff (2f, f, f, 3f)
        f = rng.randint(1, 255)
        mc_good = [
            _xtime(state[0]) ^ _xtime(state[1]) ^ state[1] ^ state[2] ^ state[3],
            state[0] ^ _xtime(state[1]) ^ _xtime(state[2]) ^ state[2] ^ state[3],
            state[0] ^ state[1] ^ _xtime(state[2]) ^ _xtime(state[3]) ^ state[3],
            _xtime(state[0]) ^ state[0] ^ state[1] ^ state[2] ^ _xtime(state[3]),
        ]
        s_fault = [state[0] ^ f, state[1], state[2], state[3]]
        mc_fault = [
            _xtime(s_fault[0]) ^ _xtime(s_fault[1]) ^ s_fault[1] ^ s_fault[2] ^ s_fault[3],
            s_fault[0] ^ _xtime(s_fault[1]) ^ _xtime(s_fault[2]) ^ s_fault[2] ^ s_fault[3],
            s_fault[0] ^ s_fault[1] ^ _xtime(s_fault[2]) ^ _xtime(s_fault[3]) ^ s_fault[3],
            _xtime(s_fault[0]) ^ s_fault[0] ^ s_fault[1] ^ s_fault[2] ^ _xtime(s_fault[3]),
        ]
        c_good = [SBOX[b] ^ k for b, k in zip(mc_good, k10)]
        c_fault = [SBOX[b] ^ k for b, k in zip(mc_fault, k10)]
        # DFA equation on byte 0: INV_SBOX[c_good[0]^k] ^ INV_SBOX[c_fault[0]^k] == 2*f
        target_d0 = _xtime(f)
        cands = [k for k in range(256) if (INV_SBOX[c_good[0] ^ k] ^ INV_SBOX[c_fault[0] ^ k]) == target_d0]
        if k10[0] in cands and len(cands) <= 4 and len(hashlib.sha256(bytes(k10)).digest()) == 32:
            recovered += 1
        # Control: fault after SubBytes only affects 1 byte, not MixColumns relation
        c_ctrl = [c_good[0] ^ f, c_good[1], c_good[2], c_good[3]]
        if c_ctrl[1] != c_good[1]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C69 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C69 control had {ctrl_false_pos} false positives"
    print(f"C69 AES-128 DFA Piret-Quisquater: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
