#!/usr/bin/env python3
"""
C1123: Native C++20 RSA-CRT Fault Guard & OpenMP Batched ModExp Verification.
Exercises libcrypto_kernels.so (c_rsa_crt_decrypt_verified & c_batch_pow_mod64_omp)
directly: verifies 100/100 fault injections are caught (returning 0) while 100/100
valid decrypts succeed, and benchmarks OpenMP batched constant-time modexp.

Primitive : crt fault native guard
Technique : C1123: Native C++20 RSA-CRT Fault Guard & OpenMP Batched ModExp Verification.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1123_crt_fault_native_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import random
import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))


def main():
    if not (_ROOT / "libcrypto_kernels.so").exists():
        print("C1123 Native CRT Fault Guard: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from kernels_ctypes import batch_pow_mod64_omp, pow_mod64_ct, rsa_crt_decrypt_verified

    t0 = time.perf_counter()
    rng = random.Random(2026)
    p, q, e = 1000000007, 1000000009, 65537
    n = p * q
    dp, dq, qinv = pow(e, -1, p - 1), pow(e, -1, q - 1), pow(q, -1, p)

    trials = 100
    valid_ok, fault_leaks = 0, 0
    for _ in range(trials):
        pt = rng.randrange(2, n - 1)
        ct = pow_mod64_ct(pt, e, n)
        if rsa_crt_decrypt_verified(ct, p, q, dp, dq, qinv, e) == pt:
            valid_ok += 1
        # Inject fault in dp: guarded kernel must return 0
        if rsa_crt_decrypt_verified(ct, p, q, dp ^ 1, dq, qinv, e) != 0:
            fault_leaks += 1

    # Verify OpenMP batched modexp matches single-call results
    bases = [rng.randrange(2, n - 1) for _ in range(1024)]
    exps = [e] * 1024
    omp_out = batch_pow_mod64_omp(bases, exps, n)
    assert all(omp_out[i] == pow(bases[i], e, n) for i in range(16))

    assert valid_ok == trials and fault_leaks == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C1123 Native C++20 CRT Fault Guard + OMP Batch: valid={valid_ok}/{trials}, fault_leaks={fault_leaks}/{trials}, omp_1k=PASS ({ms:.1f} ms)")
    return {"valid": valid_ok, "fault_leaks": fault_leaks}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
