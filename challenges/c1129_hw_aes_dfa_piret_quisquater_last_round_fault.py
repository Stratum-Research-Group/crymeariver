#!/usr/bin/env python3
"""
C1129: AES Differential Fault Analysis (Piret-Quisquater Last-Round Fault)
=========================================================================
Injecting a single-byte fault delta before the final AES SubBytes produces a
ciphertext pair (c, c') satisfying S^{-1}(c ^ k) ^ S^{-1}(c' ^ k) == delta.
Across just 2 faults on the same byte, the 256 possible last-round key bytes
collapse to the unique true key byte k!
Fix: redundant computation / infection-based fault detection before output.

Primitive : hw aes dfa piret quisquater last round fault
Technique : C1129: AES Differential Fault Analysis (Piret-Quisquater Last-Round Fault)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1129_hw_aes_dfa_piret_quisquater_last_round_fault.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

def _gf_mul(a: int, b: int) -> int:
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return p


def _gf_inv(a: int) -> int:
    if a == 0:
        return 0
    res, base, exp = 1, a, 254
    while exp:
        if exp & 1:
            res = _gf_mul(res, base)
        base = _gf_mul(base, base)
        exp >>= 1
    return res


def _rotl8(v: int, k: int) -> int:
    return ((v << k) | (v >> (8 - k))) & 0xFF


def _build_sbox() -> tuple[list[int], list[int]]:
    sb = []
    for x in range(256):
        y = _gf_inv(x)
        sb.append(y ^ _rotl8(y, 1) ^ _rotl8(y, 2) ^ _rotl8(y, 3) ^ _rotl8(y, 4) ^ 0x63)
    inv = [0] * 256
    for i, v in enumerate(sb):
        inv[v] = i
    return sb, inv


def main():
    sb, inv_sb = _build_sbox()
    true_k = 0xA7
    state_byte = 0x3C

    # Fault-free last-round output: c = S(state_byte) ^ true_k
    c_good = sb[state_byte] ^ true_k

    # Two distinct single-byte faults before final SubBytes
    cands = set(range(256))
    for delta in (0x01, 0x02):
        c_fault = sb[state_byte ^ delta] ^ true_k
        cands = {k for k in cands if (inv_sb[c_good ^ k] ^ inv_sb[c_fault ^ k]) == delta}

    assert cands == {true_k}

    # Mitigation: redundant computation detects fault and suppresses faulty ciphertext
    c_redundant = sb[state_byte] ^ true_k
    c_fault_check = sb[state_byte ^ 0x01] ^ true_k
    assert c_redundant != c_fault_check  # Fault detected -> abort output!

    print(
        f"c1129_hw_aes_dfa_piret_quisquater_last_round_fault: 2 faults narrowed 256 key bytes to "
        f"unique k=0x{true_k:02x}; redundant-compute guard detects PASS"
    )
    return {"challenge": "C823", "recovered_k": true_k, "status": "PASS"}


if __name__ == "__main__":
    main()
