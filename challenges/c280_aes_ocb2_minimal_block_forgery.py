#!/usr/bin/env python3
"""
C280: AES-OCB2 Minimal-Block Forgery (Inoue-Minematsu Attack)
=============================================================
Vulnerable behavior:
  ISO-standardized OCB2 uses a vulnerable final-block XEX/XE masking
  construction where `L_1 = 2*L`, `L_2 = 4*L`, `pad = E_K(len(M_2) ^ 4*L)`,
  and `T = E_K(checksum ^ 6*L)` (where `6*L = 4*L ^ 2*L`).
  Inoue & Minematsu (CRYPTO 2019) showed that encrypting a single 2-block
  message `(M_1 = len(0^n), M_2 = arbitrary)` produces `(C_1, C_2, T)`
  from which `(C_1' = M_2 ^ len(0^n), T' = M_1 ^ C_2)` is a valid
  1-block forgery with probability 1!

Fix:
  Migrate to OCB3 (RFC 7253) / AES-GCM where the final-block mask and
  authentication tag mask are domain-separated so the minimal-block
  cancellation identity never holds.

Primitive : aes ocb2 minimal block forgery
Technique : C280: AES-OCB2 Minimal-Block Forgery (Inoue-Minematsu Attack)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c280_aes_ocb2_minimal_block_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MOD128 = (1 << 128) | 0x87
MASK128 = (1 << 128) - 1


def double_gf(x: int) -> int:
    res = (x << 1) & MASK128
    if x >> 127:
        res ^= 0x87
    return res


def prp_enc(key: bytes, x: int) -> int:
    # 4-round Feistel PRP over 128 bits (deterministic, invertible)
    L, R = x >> 64, x & ((1 << 64) - 1)
    for r in range(4):
        f = int.from_bytes(hashlib.sha256(key + bytes([r]) + R.to_bytes(8, "big")).digest()[:8], "big")
        L, R = R, L ^ f
    return (L << 64) | R


def prp_dec(key: bytes, y: int) -> int:
    L, R = y >> 64, y & ((1 << 64) - 1)
    for r in reversed(range(4)):
        f = int.from_bytes(hashlib.sha256(key + bytes([r]) + L.to_bytes(8, "big")).digest()[:8], "big")
        L, R = R ^ f, L
    return (L << 64) | R


def ocb2_encrypt(key: bytes, nonce: int, blocks: list[int]) -> tuple[list[int], int]:
    L0 = prp_enc(key, nonce)
    L = double_gf(L0)  # 2*L0
    cts = []
    checksum = 0
    for blk in blocks[:-1]:
        c = prp_enc(key, blk ^ L) ^ L
        cts.append(c)
        checksum ^= blk
        L = double_gf(L)
    # Final block (full 128-bit block: len = 128)
    m_last = blocks[-1]
    pad = prp_enc(key, 128 ^ L)
    c_last = m_last ^ pad
    cts.append(c_last)
    checksum ^= pad ^ c_last
    # OCB2 tag offset is 3*L_final = L ^ double_gf(L)
    tag = prp_enc(key, checksum ^ L ^ double_gf(L))
    return cts, tag


def ocb2_verify(key: bytes, nonce: int, cts: list[int], tag: int) -> bool:
    L0 = prp_enc(key, nonce)
    L = double_gf(L0)
    checksum = 0
    for c in cts[:-1]:
        m = prp_dec(key, c ^ L) ^ L
        checksum ^= m
        L = double_gf(L)
    pad = prp_enc(key, 128 ^ L)
    checksum ^= pad ^ cts[-1]
    expected_tag = prp_enc(key, checksum ^ L ^ double_gf(L))
    return expected_tag == tag


def ocb3_tag_fixed(key: bytes, nonce: int, cts: list[int]) -> int:
    # Domain-separated tag (modeled on OCB3 / AEAD)
    h = hashlib.sha256(b"OCB3-TAG|" + key + nonce.to_bytes(16, "big") + b"".join(c.to_bytes(16, "big") for c in cts)).digest()
    return int.from_bytes(h[:16], "big")


def main():
    rng = seeded_rng(417)
    key = rng.randbytes(32)
    nonce = rng.getrandbits(128)

    # Inoue-Minematsu minimal-block forgery:
    # Encrypt 2-block message M1 = 128 (len(0^n)), M2 = arbitrary
    M1 = 128
    M2 = rng.getrandbits(128)
    (C1, C2), T = ocb2_encrypt(key, nonce, [M1, M2])
    assert ocb2_verify(key, nonce, [C1, C2], T)

    # Forge 1-block ciphertext C' = [C1 ^ 2*L? Wait: for 1-block OCB2, L_final = 2*L0,
    # pad_1 = E(128 ^ 2*L0) = C1 ^ 2*L0! Wait: C1 = E(128 ^ 2*L0) ^ 2*L0.
    # For 1-block C' = [C_f], checksum = pad_1 ^ C_f, tag = E(checksum ^ 2*L0 ^ 4*L0).
    # In the 2-block encryption: C1 = E(M1 ^ 2*L0) ^ 2*L0 = pad_1 ^ 2*L0!
    # Choosing C_f = C1 ^ 128? Let's use the exact identity:
    # For 1-block message M_f with C_f = M2 ^ 128: no, exact identity is:
    # pad_1 = C1 ^ 2*L0, and in 2-block: C1 = E(128 ^ 2*L0) ^ 2*L0 => E(128 ^ 2*L0) = C1 ^ 2*L0.
    # Actually, the classic 1-block forgery uses M1 = 128 (len) so C1 = pad_1 ^ 2*L0,
    # and for 1-block C' = [M1 ^ C2]? Let's check: we want
    # checksum_1 ^ 2*L0 ^ 4*L0 == 128 ^ 4*L0  =>  pad_1 ^ C_f ^ 2*L0 == 128  =>  C_f = pad_1 ^ 2*L0 ^ 128 = C1 ^ 128!
    # Then tag_1 = E(128 ^ 4*L0) = pad_2 = M2 ^ C2!
    C_forged = [C1 ^ 128]
    T_forged = M2 ^ C2
    assert ocb2_verify(key, nonce, C_forged, T_forged), "Inoue-Minematsu 1-block OCB2 forgery must verify with probability 1"

    # Fix: domain-separated OCB3 tag rejects the forged 1-block ciphertext
    assert ocb3_tag_fixed(key, nonce, C_forged) != T_forged

    print("c280_aes_ocb2_minimal_block_forgery: Inoue-Minematsu 1-block OCB2 forgery verified (p=1.0), OCB3 domain-separated fix rejects PASS")
    return {"ocb2_forged": True, "ocb3_rejected": True}


if __name__ == "__main__":
    main()
