#!/usr/bin/env python3
"""
Unit tests for all C++20 branchless/constant-time kernels in libcrypto_kernels.so
via kernels_ctypes.py, comparing against Python reference implementations over
edge values and random inputs.
"""
import os
import secrets
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kernels_ctypes

try:
    import pytest
    pytestmark = pytest.mark.ct_kernels
except ImportError:
    pass

MASK64 = (1 << 64) - 1
EDGES_U64 = [0, 1, 2, (1 << 63) - 1, 1 << 63, MASK64 - 1, MASK64]


def test_ct_eq_lt_zero_nonzero():
    for a in EDGES_U64:
        assert kernels_ctypes.ct_zero_u64(a) == (1 if a == 0 else 0)
        assert kernels_ctypes.ct_nonzero_u64(a) == (1 if a != 0 else 0)
        for b in EDGES_U64:
            assert kernels_ctypes.ct_eq_u64(a, b) == (1 if a == b else 0)
            assert kernels_ctypes.ct_lt_u64(a, b) == (1 if a < b else 0)
            assert kernels_ctypes.ct_min_u64(a, b) == min(a, b)
            assert kernels_ctypes.ct_max_u64(a, b) == max(a, b)


def test_ct_select_and_cswap_cond_values():
    for cond in (0, 1, 2, 3, 254, 255):
        bit = cond & 1
        a, b = 0x1122334455667788, 0x99AABBCCDDEEFF00
        assert kernels_ctypes.select_u64_ct(a, b, cond) == (b if bit else a)
        x, y = kernels_ctypes.ct_cswap_u64(a, b, cond)
        assert (x, y) == ((b, a) if bit else (a, b))

        dst = bytearray(b"\xAA" * 32)
        src = b"\x55" * 32
        kernels_ctypes.ct_memcpy_if(dst, src, cond)
        assert bytes(dst) == (src if bit else b"\xAA" * 32)

        ba, bb = bytearray(b"\x11" * 32), bytearray(b"\x22" * 32)
        kernels_ctypes.ct_cswap_bytes(ba, bb, cond)
        assert (bytes(ba), bytes(bb)) == ((b"\x22" * 32, b"\x11" * 32) if bit else (b"\x11" * 32, b"\x22" * 32))


def test_ct_rotate_bswap_popcount():
    for x in EDGES_U64 + [0x0123456789ABCDEF, secrets.randbits(64)]:
        assert kernels_ctypes.ct_bswap64(x) == int.from_bytes(x.to_bytes(8, "big"), "little")
        assert kernels_ctypes.ct_popcount64(x) == x.bit_count()
        for r in (0, 1, 31, 32, 63, 64, 65, 127, 128):
            s = r & 63
            exp_l = ((x << s) | (x >> ((64 - s) & 63))) & MASK64
            exp_r = ((x >> s) | (x << ((64 - s) & 63))) & MASK64
            assert kernels_ctypes.ct_rotl64(x, r) == exp_l
            assert kernels_ctypes.ct_rotr64(x, r) == exp_r


def test_ct_memzero_and_memcmp():
    buf = bytearray(os.urandom(64))
    kernels_ctypes.ct_memzero(buf)
    assert all(b == 0 for b in buf)
    a = os.urandom(32)
    b = bytes([a[0] ^ 1]) + a[1:]
    assert kernels_ctypes.memcmp_ct(a, a) is True
    assert kernels_ctypes.memcmp_ct(a, b) is False
    assert kernels_ctypes.bench_memcmp_ct(a, b, 1000) >= 0
    assert kernels_ctypes.bench_memcmp_early_exit(a, b, 1000) >= 0


def test_ct_clz_ctz_absdiff_satsub():
    for x in EDGES_U64 + [1 << k for k in (0, 1, 31, 32, 62, 63)]:
        assert kernels_ctypes.ct_clz64(x) == 64 - x.bit_length()
        exp_ctz = 64 if x == 0 else (x & -x).bit_length() - 1
        assert kernels_ctypes.ct_ctz64(x) == exp_ctz
    for a in EDGES_U64:
        for b in EDGES_U64:
            assert kernels_ctypes.ct_abs_diff_u64(a, b) == abs(a - b)
            assert kernels_ctypes.ct_sat_sub_u64(a, b) == max(0, a - b)


def test_ct_ge_clamp_parity_abs_bitrev_cneg():
    for a in EDGES_U64:
        assert kernels_ctypes.ct_parity_u64(a) == (a.bit_count() & 1)
        assert kernels_ctypes.ct_bitrev64(a) == int(f"{a:064b}"[::-1], 2)
        for b in EDGES_U64:
            assert kernels_ctypes.ct_ge_u64(a, b) == (1 if a >= b else 0)
    for x in (0, 5, 10, 50, 100, 200):
        assert kernels_ctypes.ct_clamp_u64(x, 10, 100) == max(10, min(100, x))
    for v in (0, 1, -1, 42, -42, (1 << 62), -(1 << 62)):
        assert kernels_ctypes.ct_abs_i64(v) == abs(v)
    mod = 1000000007
    for a in (0, 1, 7, mod - 1):
        assert kernels_ctypes.ct_cneg_mod64(a, mod, 0) == a
        assert kernels_ctypes.ct_cneg_mod64(a, mod, 1) == ((mod - a) % mod)


def test_ct_pqc_and_symmetric_kernels():
    # ML-KEM q=3329 Barrett reduction + NTT butterfly
    for a in (-3329 * 4, -1, 0, 1, 3328, 3329, 3330, 32767, -32768):
        r = kernels_ctypes.ct_barrett_reduce_q3329(a)
        assert (r - a) % 3329 == 0
        assert -3329 < r < 3329
    u, v = kernels_ctypes.ct_kyber_ntt_butterfly(1234, 567, 17)
    t = (567 * 17) % 3329
    assert (u - (1234 + t)) % 3329 == 0
    assert (v - (1234 - t)) % 3329 == 0

    # ML-DSA q=8380417 reduction
    for a in (-8380417 * 3, -1, 0, 1, 8380417, 8380418, 1 << 28):
        r = kernels_ctypes.ct_reduce_q8380417(a)
        assert (r - a) % 8380417 == 0
        assert -8380417 < r < 8380417

    # AES GF(2^8) mul (x^8 + x^4 + x^3 + x + 1 = 0x11B)
    def ref_gf256(x: int, y: int) -> int:
        p = 0
        for _ in range(8):
            if y & 1:
                p ^= x
            hi = x & 0x80
            x = (x << 1) & 0xFF
            if hi:
                x ^= 0x1B
            y >>= 1
        return p

    for a in (0, 1, 2, 3, 0x57, 0x83, 0xFF):
        for b in (0, 1, 2, 0x13, 0xCA, 0xFF):
            assert kernels_ctypes.ct_gf256_mul(a, b) == ref_gf256(a, b)

    # ChaCha20 quarter round (RFC 8439 Section 2.1.1 test vector)
    qr = kernels_ctypes.ct_chacha20_qr([0x11111111, 0x01020304, 0x9B8D6F43, 0x01234567])
    assert qr == [0xEA2A92F4, 0xCB1CF8CE, 0x4581472E, 0x5881C4BB]

    # X25519 scalar clamp
    sk = bytearray(b"\xFF" * 32)
    kernels_ctypes.ct_x25519_clamp_scalar(sk)
    assert (sk[0] & 7) == 0
    assert (sk[31] & 0x80) == 0
    assert (sk[31] & 0x40) == 0x40

    # Keccak Chi row
    row = [0x0123456789ABCDEF, 0xFEDCBA9876543210, 0x5555555555555555, 0xAAAAAAAAAAAAAAAA, 0x13579BDF2468ACE0]
    exp_chi = [row[i] ^ ((~row[(i + 1) % 5] & MASK64) & row[(i + 2) % 5]) for i in range(5)]
    assert kernels_ctypes.ct_keccak_chi_row(row) == exp_chi

    # SHA-256 single round step
    st0 = [0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19]
    st1 = kernels_ctypes.ct_sha256_round_step(st0, 0x428A2F98, 0x61626380)
    assert len(st1) == 8 and st1[1] == st0[0] and st1[5] == st0[4]

    # Secure zeroize + cmov_bytes + SIMD S-box
    buf = bytearray(os.urandom(48))
    kernels_ctypes.ct_secure_zeroize(buf)
    assert all(b == 0 for b in buf)
    dst = bytearray(b"\x11" * 16)
    kernels_ctypes.ct_cmov_bytes(dst, b"\x22" * 16, 0)
    assert bytes(dst) == b"\x11" * 16
    kernels_ctypes.ct_cmov_bytes(dst, b"\x22" * 16, 1)
    assert bytes(dst) == b"\x22" * 16
    sbox = bytes((i * 37 + 11) & 0xFF for i in range(256))
    for idx in (0, 1, 127, 128, 255):
        assert kernels_ctypes.ct_sbox_lookup_simd(sbox, idx) == sbox[idx]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("test_kernels: ALL PASS")
