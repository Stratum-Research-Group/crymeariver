#!/usr/bin/env python3
"""Python ctypes wrapper for libcrypto_kernels.so."""

import ctypes
from pathlib import Path

_LIB_PATH = Path(__file__).with_name("libcrypto_kernels.so")
_lib = ctypes.CDLL(str(_LIB_PATH))

_lib.c_pow_mod64_ct.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
_lib.c_pow_mod64_ct.restype = ctypes.c_uint64

_lib.c_pow_mod64_vartime.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
_lib.c_pow_mod64_vartime.restype = ctypes.c_uint64

_lib.c_batch_pow_mod64_omp.argtypes = [
    ctypes.POINTER(ctypes.c_uint64),
    ctypes.POINTER(ctypes.c_uint64),
    ctypes.c_uint64,
    ctypes.POINTER(ctypes.c_uint64),
    ctypes.c_int,
]
_lib.c_batch_pow_mod64_omp.restype = None

_lib.c_sbox_ct_lookup.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint8]
_lib.c_sbox_ct_lookup.restype = ctypes.c_uint8

_lib.c_memcmp_ct.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.POINTER(ctypes.c_uint8), ctypes.c_int]
_lib.c_memcmp_ct.restype = ctypes.c_int

_lib.c_select_u64_ct.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
_lib.c_select_u64_ct.restype = ctypes.c_uint64

_lib.c_ct_cswap_u64.argtypes = [ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_uint64), ctypes.c_uint64]
_lib.c_ct_cswap_u64.restype = None

_lib.c_add_mod64_ct.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
_lib.c_add_mod64_ct.restype = ctypes.c_uint64

_lib.c_sub_mod64_ct.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
_lib.c_sub_mod64_ct.restype = ctypes.c_uint64

_lib.c_mul_mod64_ct.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
_lib.c_mul_mod64_ct.restype = ctypes.c_uint64

_lib.c_inv_mod64_ct.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_inv_mod64_ct.restype = ctypes.c_uint64

_lib.c_ct_eq_u64.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_eq_u64.restype = ctypes.c_uint64

_lib.c_ct_lt_u64.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_lt_u64.restype = ctypes.c_uint64

_lib.c_ct_zero_u64.argtypes = [ctypes.c_uint64]
_lib.c_ct_zero_u64.restype = ctypes.c_uint64

_lib.c_ct_nonzero_u64.argtypes = [ctypes.c_uint64]
_lib.c_ct_nonzero_u64.restype = ctypes.c_uint64

_lib.c_ct_memzero.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_int]
_lib.c_ct_memzero.restype = None

_lib.c_ct_memcpy_if.argtypes = [
    ctypes.POINTER(ctypes.c_uint8),
    ctypes.POINTER(ctypes.c_uint8),
    ctypes.c_int,
    ctypes.c_uint8,
]
_lib.c_ct_memcpy_if.restype = None

_lib.c_ct_cswap_bytes.argtypes = [
    ctypes.POINTER(ctypes.c_uint8),
    ctypes.POINTER(ctypes.c_uint8),
    ctypes.c_int,
    ctypes.c_uint8,
]
_lib.c_ct_cswap_bytes.restype = None

_lib.c_ct_min_u64.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_min_u64.restype = ctypes.c_uint64

_lib.c_ct_max_u64.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_max_u64.restype = ctypes.c_uint64

_lib.c_ct_rotl64.argtypes = [ctypes.c_uint64, ctypes.c_uint32]
_lib.c_ct_rotl64.restype = ctypes.c_uint64

_lib.c_ct_rotr64.argtypes = [ctypes.c_uint64, ctypes.c_uint32]
_lib.c_ct_rotr64.restype = ctypes.c_uint64

_lib.c_ct_bswap64.argtypes = [ctypes.c_uint64]
_lib.c_ct_bswap64.restype = ctypes.c_uint64

_lib.c_ct_popcount64.argtypes = [ctypes.c_uint64]
_lib.c_ct_popcount64.restype = ctypes.c_uint64

_lib.c_ct_clz64.argtypes = [ctypes.c_uint64]
_lib.c_ct_clz64.restype = ctypes.c_uint64

_lib.c_ct_ctz64.argtypes = [ctypes.c_uint64]
_lib.c_ct_ctz64.restype = ctypes.c_uint64

_lib.c_ct_abs_diff_u64.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_abs_diff_u64.restype = ctypes.c_uint64

_lib.c_ct_sat_sub_u64.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_sat_sub_u64.restype = ctypes.c_uint64

_lib.c_bench_memcmp_ct.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
_lib.c_bench_memcmp_ct.restype = ctypes.c_int64

_lib.c_bench_memcmp_early_exit.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
_lib.c_bench_memcmp_early_exit.restype = ctypes.c_int64

_lib.c_bench_sbox_ct.argtypes = [ctypes.c_char_p, ctypes.c_uint8, ctypes.c_int]
_lib.c_bench_sbox_ct.restype = ctypes.c_int64

_lib.c_tonelli_shanks.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_tonelli_shanks.restype = ctypes.c_uint64

_lib.c_rsa_crt_decrypt_verified.argtypes = [ctypes.c_uint64] * 7
_lib.c_rsa_crt_decrypt_verified.restype = ctypes.c_uint64


def pow_mod64_ct(base: int, exp: int, mod: int) -> int:
    return _lib.c_pow_mod64_ct(base, exp, mod)


def pow_mod64_vartime(base: int, exp: int, mod: int) -> int:
    return _lib.c_pow_mod64_vartime(base, exp, mod)


def batch_pow_mod64_omp(bases: list[int], exps: list[int], mod: int) -> list[int]:
    n = len(bases)
    arr_t = ctypes.c_uint64 * n
    b_arr, e_arr, o_arr = arr_t(*bases), arr_t(*exps), arr_t()
    _lib.c_batch_pow_mod64_omp(b_arr, e_arr, mod, o_arr, n)
    return list(o_arr)


def sbox_ct_lookup(table: bytes, idx: int) -> int:
    arr = (ctypes.c_uint8 * 256).from_buffer_copy(table)
    return int(_lib.c_sbox_ct_lookup(arr, idx))


def memcmp_ct(a: bytes, b: bytes) -> bool:
    if len(a) != len(b):
        return False
    n = len(a)
    arr_a = (ctypes.c_uint8 * n).from_buffer_copy(a)
    arr_b = (ctypes.c_uint8 * n).from_buffer_copy(b)
    return _lib.c_memcmp_ct(arr_a, arr_b, n) == 0


def select_u64_ct(a: int, b: int, cond: int) -> int:
    return int(_lib.c_select_u64_ct(a, b, cond))


def ct_cswap_u64(a: int, b: int, cond: int) -> tuple[int, int]:
    ca, cb = ctypes.c_uint64(a), ctypes.c_uint64(b)
    _lib.c_ct_cswap_u64(ctypes.byref(ca), ctypes.byref(cb), cond)
    return int(ca.value), int(cb.value)


def add_mod64_ct(a: int, b: int, mod: int) -> int:
    return int(_lib.c_add_mod64_ct(a, b, mod))


def sub_mod64_ct(a: int, b: int, mod: int) -> int:
    return int(_lib.c_sub_mod64_ct(a, b, mod))


def mul_mod64_ct(a: int, b: int, mod: int) -> int:
    return int(_lib.c_mul_mod64_ct(a, b, mod))


def inv_mod64_ct(a: int, prime_mod: int) -> int:
    return int(_lib.c_inv_mod64_ct(a, prime_mod))


def ct_eq_u64(a: int, b: int) -> int:
    return int(_lib.c_ct_eq_u64(a, b))


def ct_lt_u64(a: int, b: int) -> int:
    return int(_lib.c_ct_lt_u64(a, b))


def ct_zero_u64(a: int) -> int:
    return int(_lib.c_ct_zero_u64(a))


def ct_nonzero_u64(a: int) -> int:
    return int(_lib.c_ct_nonzero_u64(a))


def ct_memzero(buf: bytearray) -> None:
    n = len(buf)
    arr = (ctypes.c_uint8 * n).from_buffer(buf)
    _lib.c_ct_memzero(arr, n)


def ct_memcpy_if(dst: bytearray, src: bytes, cond: int) -> None:
    n = len(dst)
    assert len(src) == n
    dst_arr = (ctypes.c_uint8 * n).from_buffer(dst)
    src_arr = (ctypes.c_uint8 * n).from_buffer_copy(src)
    _lib.c_ct_memcpy_if(dst_arr, src_arr, n, cond & 1)


def ct_cswap_bytes(a: bytearray, b: bytearray, cond: int) -> None:
    n = len(a)
    assert len(b) == n
    a_arr = (ctypes.c_uint8 * n).from_buffer(a)
    b_arr = (ctypes.c_uint8 * n).from_buffer(b)
    _lib.c_ct_cswap_bytes(a_arr, b_arr, n, cond & 1)


def ct_min_u64(a: int, b: int) -> int:
    return _lib.c_ct_min_u64(a, b)


def ct_max_u64(a: int, b: int) -> int:
    return _lib.c_ct_max_u64(a, b)


def ct_rotl64(x: int, r: int) -> int:
    return _lib.c_ct_rotl64(x, r)


def ct_rotr64(x: int, r: int) -> int:
    return _lib.c_ct_rotr64(x, r)


def ct_bswap64(x: int) -> int:
    return _lib.c_ct_bswap64(x)


def ct_popcount64(x: int) -> int:
    return _lib.c_ct_popcount64(x)


def ct_clz64(x: int) -> int:
    return _lib.c_ct_clz64(x)


def ct_ctz64(x: int) -> int:
    return _lib.c_ct_ctz64(x)


def ct_abs_diff_u64(a: int, b: int) -> int:
    return _lib.c_ct_abs_diff_u64(a, b)


def ct_sat_sub_u64(a: int, b: int) -> int:
    return _lib.c_ct_sat_sub_u64(a, b)


def bench_memcmp_ct(a: bytes, b: bytes, iters: int = 200000) -> int:
    assert len(a) == len(b)
    return int(_lib.c_bench_memcmp_ct(a, b, len(a), iters))


def bench_memcmp_early_exit(a: bytes, b: bytes, iters: int = 200000) -> int:
    assert len(a) == len(b)
    return int(_lib.c_bench_memcmp_early_exit(a, b, len(a), iters))


def bench_sbox_ct(table: bytes, idx: int, iters: int = 100000) -> int:
    assert len(table) == 256
    return int(_lib.c_bench_sbox_ct(table, idx & 0xFF, iters))


def tonelli_shanks(n: int, p: int) -> int:
    return _lib.c_tonelli_shanks(n, p)


def rsa_crt_decrypt_verified(ct: int, p: int, q: int, dp: int, dq: int, qinv: int, e: int) -> int:
    return _lib.c_rsa_crt_decrypt_verified(ct, p, q, dp, dq, qinv, e)


_lib.c_dudect_pow_mod64_t.argtypes = [ctypes.c_uint32]
_lib.c_dudect_pow_mod64_t.restype = ctypes.c_double
_lib.c_dudect_memcmp_t.argtypes = [ctypes.c_uint32]
_lib.c_dudect_memcmp_t.restype = ctypes.c_double
_lib.c_dudect_sbox_t.argtypes = [ctypes.c_uint32]
_lib.c_dudect_sbox_t.restype = ctypes.c_double
_lib.c_dudect_pow_mod896_t.argtypes = [ctypes.c_uint32]
_lib.c_dudect_pow_mod896_t.restype = ctypes.c_double
_lib.c_ct_sbox_lookup_simd.argtypes = [ctypes.c_char_p, ctypes.c_uint8]
_lib.c_ct_sbox_lookup_simd.restype = ctypes.c_uint8
_lib.c_ct_barrett_reduce_q3329.argtypes = [ctypes.c_int32]
_lib.c_ct_barrett_reduce_q3329.restype = ctypes.c_int32
_lib.c_ct_secure_zeroize.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
_lib.c_ct_secure_zeroize.restype = None
_lib.c_ct_ge_u64.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_ge_u64.restype = ctypes.c_uint64
_lib.c_ct_clamp_u64.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_clamp_u64.restype = ctypes.c_uint64
_lib.c_ct_kyber_ntt_butterfly.argtypes = [ctypes.POINTER(ctypes.c_int16), ctypes.POINTER(ctypes.c_int16), ctypes.c_int16]
_lib.c_ct_kyber_ntt_butterfly.restype = None
_lib.c_ct_reduce_q8380417.argtypes = [ctypes.c_int64]
_lib.c_ct_reduce_q8380417.restype = ctypes.c_int32
_lib.c_ct_gf256_mul.argtypes = [ctypes.c_uint8, ctypes.c_uint8]
_lib.c_ct_gf256_mul.restype = ctypes.c_uint8
_lib.c_ct_chacha20_qr.argtypes = [ctypes.POINTER(ctypes.c_uint32)]
_lib.c_ct_chacha20_qr.restype = None
_lib.c_ct_x25519_clamp_scalar.argtypes = [ctypes.c_void_p]
_lib.c_ct_x25519_clamp_scalar.restype = None
_lib.c_ct_cmov_bytes.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_uint64]
_lib.c_ct_cmov_bytes.restype = None
_lib.c_ct_parity_u64.argtypes = [ctypes.c_uint64]
_lib.c_ct_parity_u64.restype = ctypes.c_uint64
_lib.c_ct_abs_i64.argtypes = [ctypes.c_int64]
_lib.c_ct_abs_i64.restype = ctypes.c_int64
_lib.c_ct_sha256_round_step.argtypes = [ctypes.POINTER(ctypes.c_uint32), ctypes.c_uint32, ctypes.c_uint32]
_lib.c_ct_sha256_round_step.restype = None
_lib.c_ct_keccak_chi_row.argtypes = [ctypes.POINTER(ctypes.c_uint64)]
_lib.c_ct_keccak_chi_row.restype = None
_lib.c_ct_bitrev64.argtypes = [ctypes.c_uint64]
_lib.c_ct_bitrev64.restype = ctypes.c_uint64
_lib.c_ct_cneg_mod64.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
_lib.c_ct_cneg_mod64.restype = ctypes.c_uint64


def dudect_pow_mod64_t(samples: int = 1000) -> float:
    return float(_lib.c_dudect_pow_mod64_t(samples))


def dudect_memcmp_t(samples: int = 1000) -> float:
    return float(_lib.c_dudect_memcmp_t(samples))


def dudect_sbox_t(samples: int = 1000) -> float:
    return float(_lib.c_dudect_sbox_t(samples))


def dudect_pow_mod896_t(samples: int = 64) -> float:
    return float(_lib.c_dudect_pow_mod896_t(samples))


def ct_sbox_lookup_simd(table: bytes, idx: int) -> int:
    assert len(table) == 256
    return int(_lib.c_ct_sbox_lookup_simd(table, idx & 0xFF))


def ct_barrett_reduce_q3329(a: int) -> int:
    return int(_lib.c_ct_barrett_reduce_q3329(a))


def ct_secure_zeroize(buf: bytearray) -> None:
    arr = (ctypes.c_uint8 * len(buf)).from_buffer(buf)
    _lib.c_ct_secure_zeroize(ctypes.byref(arr), len(buf))


def ct_ge_u64(a: int, b: int) -> int:
    return int(_lib.c_ct_ge_u64(a & 0xFFFFFFFFFFFFFFFF, b & 0xFFFFFFFFFFFFFFFF))


def ct_clamp_u64(x: int, lo: int, hi: int) -> int:
    return int(_lib.c_ct_clamp_u64(x & 0xFFFFFFFFFFFFFFFF, lo & 0xFFFFFFFFFFFFFFFF, hi & 0xFFFFFFFFFFFFFFFF))


def ct_kyber_ntt_butterfly(a: int, b: int, zeta: int) -> tuple[int, int]:
    ca = ctypes.c_int16(a)
    cb = ctypes.c_int16(b)
    _lib.c_ct_kyber_ntt_butterfly(ctypes.byref(ca), ctypes.byref(cb), ctypes.c_int16(zeta))
    return int(ca.value), int(cb.value)


def ct_reduce_q8380417(a: int) -> int:
    return int(_lib.c_ct_reduce_q8380417(a))


def ct_gf256_mul(a: int, b: int) -> int:
    return int(_lib.c_ct_gf256_mul(a & 0xFF, b & 0xFF))


def ct_chacha20_qr(state: list[int]) -> list[int]:
    assert len(state) == 4
    arr = (ctypes.c_uint32 * 4)(*(x & 0xFFFFFFFF for x in state))
    _lib.c_ct_chacha20_qr(arr)
    return [int(arr[i]) for i in range(4)]


def ct_x25519_clamp_scalar(scalar: bytearray) -> None:
    assert len(scalar) == 32
    arr = (ctypes.c_uint8 * 32).from_buffer(scalar)
    _lib.c_ct_x25519_clamp_scalar(ctypes.byref(arr))


def ct_cmov_bytes(dst: bytearray, src: bytes, cond: int) -> None:
    assert len(dst) == len(src)
    d_arr = (ctypes.c_uint8 * len(dst)).from_buffer(dst)
    s_arr = (ctypes.c_uint8 * len(src)).from_buffer_copy(src)
    _lib.c_ct_cmov_bytes(ctypes.byref(d_arr), ctypes.byref(s_arr), len(dst), cond & 1)


def ct_parity_u64(x: int) -> int:
    return int(_lib.c_ct_parity_u64(x & 0xFFFFFFFFFFFFFFFF))


def ct_abs_i64(x: int) -> int:
    return int(_lib.c_ct_abs_i64(x))


def ct_sha256_round_step(state: list[int], k_i: int, w_i: int) -> list[int]:
    assert len(state) == 8
    arr = (ctypes.c_uint32 * 8)(*(x & 0xFFFFFFFF for x in state))
    _lib.c_ct_sha256_round_step(arr, k_i & 0xFFFFFFFF, w_i & 0xFFFFFFFF)
    return [int(arr[i]) for i in range(8)]


def ct_keccak_chi_row(row: list[int]) -> list[int]:
    assert len(row) == 5
    arr = (ctypes.c_uint64 * 5)(*(x & 0xFFFFFFFFFFFFFFFF for x in row))
    _lib.c_ct_keccak_chi_row(arr)
    return [int(arr[i]) for i in range(5)]


def ct_bitrev64(x: int) -> int:
    return int(_lib.c_ct_bitrev64(x & 0xFFFFFFFFFFFFFFFF))


def ct_cneg_mod64(a: int, mod: int, cond: int) -> int:
    return int(_lib.c_ct_cneg_mod64(a & 0xFFFFFFFFFFFFFFFF, mod & 0xFFFFFFFFFFFFFFFF, cond & 1))


if __name__ == "__main__":
    assert pow_mod64_ct(7, 4, 15) == 1
    assert tonelli_shanks(10, 13) in (6, 7)
    p, q, e = 1000000007, 1000000009, 65537
    dp, dq, qinv = pow(e, -1, p - 1), pow(e, -1, q - 1), pow(q, -1, p)
    pt = 0x43525950
    ct = pow_mod64_ct(pt, e, p * q)
    assert rsa_crt_decrypt_verified(ct, p, q, dp, dq, qinv, e) == pt
    assert rsa_crt_decrypt_verified(ct, p, q, dp ^ 1, dq, qinv, e) == 0
    t_val = sorted(abs(dudect_pow_mod64_t(1000)) for _ in range(3))[1]
    assert t_val < 25.0, f"dudect |t|={t_val:.3f} exceeded threshold"
    print(f"SUCCESS: Python ctypes bindings (valid decrypt + fault guard + dudect |t|={abs(t_val):.3f}) verified.")
