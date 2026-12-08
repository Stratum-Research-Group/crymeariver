#!/usr/bin/env python3
"""
Benchmark throughput (ops/sec) of C++20 branchless CT kernels via kernels_ctypes.py.
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import kernels_ctypes


def bench(name: str, fn, iters: int = 50000) -> dict:
    t0 = time.perf_counter()
    for i in range(iters):
        fn(i)
    dt = time.perf_counter() - t0
    ops = int(iters / max(dt, 1e-9))
    print(f"  {name:26s}: {ops:10,d} ops/s ({dt * 1000:.2f} ms for {iters})")
    return {"kernel": name, "iters": iters, "elapsed_ms": round(dt * 1000, 3), "ops_per_sec": ops}


def main() -> int:
    print("=== Crymeariver C++20 CT Kernel Throughput (Python ctypes overhead included) ===")
    results = [
        bench("ct_select_u64", lambda i: kernels_ctypes.select_u64_ct(i, i ^ 0xFF, i & 1)),
        bench("ct_barrett_reduce_q3329", lambda i: kernels_ctypes.ct_barrett_reduce_q3329(i & 0x7FFF)),
        bench("ct_reduce_q8380417", lambda i: kernels_ctypes.ct_reduce_q8380417(i * 1024)),
        bench("ct_gf256_mul", lambda i: kernels_ctypes.ct_gf256_mul(i & 0xFF, (i >> 3) & 0xFF)),
        bench("ct_bitrev64", lambda i: kernels_ctypes.ct_bitrev64(i * 0x9E3779B97F4A7C15)),
    ]
    assert all(r["ops_per_sec"] > 50_000 for r in results)
    print(json.dumps({"status": "PASS", "benchmarks": results}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
