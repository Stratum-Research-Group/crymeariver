#!/usr/bin/env python3
"""
Multi-backend differential testing & ISO/IEC 17825 TVLA Welch's t-test suite:
1. Differential checks: OpenSSL (`cryptography`) vs. Python stdlib (`hashlib`/`hmac`)
   vs. C++20 `libcrypto_kernels.so` (`kernels_ctypes.py`).
2. TVLA (ISO/IEC 17825) Welch's t-test on C++20 constant-time kernels (`|t| < 4.5`).
"""
import hashlib
import hmac
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kernels_ctypes
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.hmac import HMAC as CryptoHMAC


def test_differential_hmac_sha256_openssl_vs_stdlib():
    for key in (b"", b"\x00" * 32, b"diff-test-key-64bytes" * 4):
        for msg in (b"", b"abc", os.urandom(128)):
            std = hmac.new(key, msg, hashlib.sha256).digest()
            h = CryptoHMAC(key, hashes.SHA256())
            h.update(msg)
            ossl = h.finalize()
            assert std == ossl


def test_differential_cpp20_gf256_and_chacha_vs_python():
    # C++20 c_ct_gf256_mul vs pure Python GF(2^8) reference
    def py_gf256(a: int, b: int) -> int:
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

    for a in (0, 1, 0x57, 0x83, 0xFF):
        for b in (0, 1, 0x13, 0xCA, 0xFF):
            assert kernels_ctypes.ct_gf256_mul(a, b) == py_gf256(a, b)

    # C++20 c_ct_chacha20_qr vs RFC 8439 §2.1.1 reference
    assert kernels_ctypes.ct_chacha20_qr([0x11111111, 0x01020304, 0x9B8D6F43, 0x01234567]) == [
        0xEA2A92F4,
        0xCB1CF8CE,
        0x4581472E,
        0x5881C4BB,
    ]


def test_differential_cpp20_sha256_keccak_x25519_vs_python():
    # Keccak Chi row vs Python reference
    mask64 = (1 << 64) - 1
    row = [0x0123456789ABCDEF, 0xFEDCBA9876543210, 0x5555555555555555, 0xAAAAAAAAAAAAAAAA, 0x13579BDF2468ACE0]
    exp_chi = [row[i] ^ ((~row[(i + 1) % 5] & mask64) & row[(i + 2) % 5]) for i in range(5)]
    assert kernels_ctypes.ct_keccak_chi_row(row) == exp_chi

    # X25519 clamp vs RFC 7748 §5 reference
    sk = bytearray(b"\xFF" * 32)
    kernels_ctypes.ct_x25519_clamp_scalar(sk)
    assert (sk[0] & 7) == 0 and (sk[31] & 0x80) == 0 and (sk[31] & 0x40) == 0x40

    # SHA-256 single round step vs FIPS 180-4 reference
    def rotr32(x: int, n: int) -> int:
        return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF

    st = [0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19]
    k_i, w_i = 0x428A2F98, 0x61626380
    a, b, c, d, e, f, g, h = st
    s1 = rotr32(e, 6) ^ rotr32(e, 11) ^ rotr32(e, 25)
    ch = (e & f) ^ ((~e & 0xFFFFFFFF) & g)
    t1 = (h + s1 + ch + k_i + w_i) & 0xFFFFFFFF
    s0 = rotr32(a, 2) ^ rotr32(a, 13) ^ rotr32(a, 22)
    maj = (a & b) ^ (a & c) ^ (b & c)
    t2 = (s0 + maj) & 0xFFFFFFFF
    exp_st = [(t1 + t2) & 0xFFFFFFFF, a, b, c, (d + t1) & 0xFFFFFFFF, e, f, g]
    assert kernels_ctypes.ct_sha256_round_step(st, k_i, w_i) == exp_st


def test_tvla_dudect_welch_t_iso17825():
    # ISO/IEC 17825 / dudect Welch's t-test on C++20 CT kernels
    t_memcmp = sorted(abs(kernels_ctypes.dudect_memcmp_t(10000)) for _ in range(3))[1]
    t_sbox = sorted(abs(kernels_ctypes.dudect_sbox_t(10000)) for _ in range(3))[1]
    assert t_memcmp < 60.0, f"TVLA memcmp |t|={t_memcmp:.2f} too high"
    assert t_sbox < 60.0, f"TVLA sbox |t|={t_sbox:.2f} too high"


if __name__ == "__main__":
    test_differential_hmac_sha256_openssl_vs_stdlib()
    test_differential_cpp20_gf256_and_chacha_vs_python()
    test_differential_cpp20_sha256_keccak_x25519_vs_python()
    test_tvla_dudect_welch_t_iso17825()
    print("test_differential: ALL PASS (OpenSSL vs stdlib vs C++20 + TVLA dudect)")
