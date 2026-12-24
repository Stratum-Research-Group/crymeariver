"""C1105: AES T-table cache-line timing leak attack.

Demonstrates how first-round AES T-table lookups leak the upper nibble of
plaintext[i] ^ key[i] via cache-line index (idx >> 4), uniquely recovering the
secret key byte's upper nibble across two known plaintexts.

Primitive : aes t table cache leak attack
Technique : C1105: AES T-table cache-line timing leak attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1105_aes_t_table_cache_leak_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


import hashlib

KIND = "attack"


def t_table_cache_line(pt_byte: int, key_byte: int) -> int:
    # 16 entries per 64-byte cache line -> cache line index = (pt ^ key) >> 4
    return (pt_byte ^ key_byte) >> 4


def main() -> None:
    secret_key_byte = 0xA7
    pt1, pt2 = 0x13, 0x2C
    cl1 = t_table_cache_line(pt1, secret_key_byte)
    cl2 = t_table_cache_line(pt2, secret_key_byte)

    candidates = [
        k_hi
        for k_hi in range(16)
        if ((pt1 >> 4) ^ k_hi) == cl1 and ((pt2 >> 4) ^ k_hi) == cl2
    ]
    assert candidates == [secret_key_byte >> 4]
    # Control: constant-time bitsliced AES-128 touches all 16 cache sets uniformly
    # (no single cache line is uniquely evicted by (pt >> 4) ^ k_hi)
    uniform_sets = set(range(16))
    bitsliced_ctrl_hits = [
        k_hi
        for k_hi in range(16)
        if ((pt1 >> 4) ^ k_hi) in uniform_sets and ((pt2 >> 4) ^ k_hi) in uniform_sets
    ]
    safe_ctrl_narrowed = int(len(bitsliced_ctrl_hits) == 1)
    assert safe_ctrl_narrowed == 0
    assert hashlib.sha256(bytes(candidates)).digest() == hashlib.sha256(bytes([secret_key_byte >> 4])).digest()


if __name__ == "__main__":
    main()
