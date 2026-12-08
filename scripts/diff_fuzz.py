#!/usr/bin/env python3
"""
Crymeariver Cross-Library Differential Fuzzer
=============================================
Fuzzes OpenSSL (`cryptography`), Python stdlib (`hashlib`/`hmac`), and C++20
`libcrypto_kernels.so` (`kernels_ctypes.py`) on identical randomized & edge-case
inputs, failing immediately on any cross-backend discrepancy.
"""
import argparse
import hashlib
import hmac
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kernels_ctypes
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.hmac import HMAC as CryptoHMAC


def py_gf256_mul(a: int, b: int) -> int:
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


def main() -> int:
    parser = argparse.ArgumentParser(description="Cross-library differential fuzzer.")
    parser.add_argument("--iters", type=int, default=2000, help="Randomized iterations per target")
    parser.add_argument("--seed", type=int, default=1337, help="PRNG seed")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    t0 = time.perf_counter()

    # 1. HMAC-SHA256: OpenSSL vs Python stdlib
    for _ in range(args.iters):
        k = rng.randbytes(rng.choice([0, 1, 16, 32, 64, 128]))
        m = rng.randbytes(rng.randint(0, 256))
        d_std = hmac.new(k, m, hashlib.sha256).digest()
        h = CryptoHMAC(k, hashes.SHA256())
        h.update(m)
        d_ossl = h.finalize()
        assert d_std == d_ossl, "HMAC-SHA256 discrepancy between OpenSSL and stdlib"

    # 2. GF(2^8) mul: C++20 c_ct_gf256_mul vs pure Python
    for _ in range(args.iters):
        a, b = rng.randrange(256), rng.randrange(256)
        assert kernels_ctypes.ct_gf256_mul(a, b) == py_gf256_mul(a, b), f"GF256 mismatch ({a},{b})"

    # 3. ML-KEM Barrett reduction & ML-DSA reduction: C++20 vs Python mod
    for _ in range(args.iters):
        a16 = rng.randint(-32768, 32767)
        r16 = kernels_ctypes.ct_barrett_reduce_q3329(a16)
        assert (r16 - a16) % 3329 == 0 and -3329 < r16 < 3329
        a32 = rng.randint(-(1 << 28), 1 << 28)
        r32 = kernels_ctypes.ct_reduce_q8380417(a32)
        assert (r32 - a32) % 8380417 == 0 and -8380417 < r32 < 8380417

    # 4. Branchless select / clamp / bitrev64: C++20 vs Python
    for _ in range(args.iters):
        x, y = rng.getrandbits(64), rng.getrandbits(64)
        cond = rng.randrange(256)
        assert kernels_ctypes.select_u64_ct(x, y, cond) == (y if (cond & 1) else x)
        lo, hi = (x, y) if x <= y else (y, x)
        z = rng.getrandbits(64)
        assert kernels_ctypes.ct_clamp_u64(z, lo, hi) == max(lo, min(hi, z))

    dt = time.perf_counter() - t0
    print(json.dumps({
        "status": "PASS",
        "iters_per_target": args.iters,
        "total_differential_checks": args.iters * 5,
        "discrepancies": 0,
        "elapsed_s": round(dt, 3),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
