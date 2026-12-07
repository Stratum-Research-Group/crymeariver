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
