# C++20 Cryptographic Kernels (`crypto_kernels.cpp`)

[crypto_kernels.cpp](crypto_kernels.cpp) implements a standalone C++20 (`-O3 -march=native -fopenmp`) cryptographic kernel suite:

1. **Multi-Limb Montgomery CIOS (`mont_mul<K>`):** Parameterized `uint64_t[K]` limb arithmetic (demonstrated at `K=14` / 896-bit, scalable to `K=48` / 3072-bit) with branchless `cswap` and `sub_mod`.
2. **Fixed-Iteration / Branchless Montgomery Ladder (`pow_mod64_ct`):** Branchless 64-bit modular exponentiation (`200,000` ops in `68.64 ms`; note: `mul_mod64` uses `__uint128_t % mod` / `__umodti3` division, so control flow is fixed-iteration/branchless rather than hardware constant-time).
3. **L1-Bucketed OpenMP Line Sieve (`bucketed_sieve_omp`):** 32 KiB cache-friendly bucketed sieving parallelized with `#pragma omp parallel for` (`1,048,576` elements in `6.86 ms`, `184,472` hits).
4. **Tonelli-Shanks Modular Square Roots (`tonelli_shanks`):** Computes $x^2 \equiv n \pmod p$ for Quadratic Sieve / GNFS factor-base offsets.
5. **RSA-CRT Decryption with Post-Sign Verification (`rsa_crt_decrypt_verified`):** Garner recombination guarded by `pow_mod64_ct(m, e, N) == ct % N` against Bellcore fault injection.
6. **GF(2) Packed `uint64_t` Linear Algebra (`gf2_rank_packed`):** 64-bit word-packed Gaussian elimination over $\mathbb{F}_2$.
7. **P-384 6-Limb Jacobian Point Representation (`JacobianP384`):** 144-byte `(X, Y, Z)` representation over `BigInt<6>` with `ec_dbl_p384_mont`.
8. **CUDA Batch ModExp (`batch_modexp.cu`):** Warp/thread-parallel 64-bit fixed-iteration `batch_pow_mod64_ct` kernel.
9. **Branchless Constant-Time Primitives & In-C++ Timing Benchmarks:**
   - Memory & buffer ops: `c_sbox_ct_lookup`, `c_memcmp_ct`, `c_ct_memzero` (`volatile uint8_t*`), `c_ct_memcpy_if`, `c_ct_cswap_bytes`.
   - 64-bit branchless arithmetic & SWAR bit-ops: `c_select_u64_ct`, `c_ct_cswap_u64`, `c_add_mod64_ct`, `c_sub_mod64_ct`, `c_mul_mod64_ct`, `c_inv_mod64_ct`, `c_ct_eq_u64`, `c_ct_lt_u64`, `c_ct_zero_u64`, `c_ct_nonzero_u64`, `c_ct_min_u64`, `c_ct_max_u64`, `c_ct_rotl64`, `c_ct_rotr64`, `c_ct_bswap64`, `c_ct_popcount64`, `c_ct_clz64`, `c_ct_ctz64`, `c_ct_abs_diff_u64`, `c_ct_sat_sub_u64`.
   - In-C++ timing benchmarks (eliminating Python `ctypes` overhead): `c_bench_memcmp_ct`, `c_bench_memcmp_early_exit` (leaky negative control), `c_bench_sbox_ct`.
10. **Python `ctypes` Bindings (`kernels_ctypes.py`) & Unit Tests (`tests/test_kernels.py`):** Exposes all C ABI exports via portable `libcrypto_kernels.so` (`-march=x86-64-v2`).

## Build & Run
```bash
make clean && make all && ./crypto_kernels
python3 kernels_ctypes.py
pytest -q tests/test_kernels.py
make doctor
```

## CPU vs. GPU (`pow_mod64_ct` & SHA-1) Benchmarks
- **`pow_mod64_ct` CPU (Ryzen 5 7600X, single-thread):** `200,000` ops in `68.64 ms` (~`2.91M` ops/sec)
- **`pow_mod64_ct` GPU (RTX 5060 Ti, `batch_modexp.cu`):** `1,048,576` ops in `146.95 ms` (~`7.14M` ops/sec)
- **SHA-1 Preimage CPU (`nist_seed_bench.cpp`, Ryzen 5 7600X OpenMP):** `20,000,000` hashes in `0.916 s` (`21.84 MH/s`) — standalone throughput benchmark for undisclosed NIST P-192..P-521 curve-seed preimages.
- **SHA-1 Preimage GPU (`nist_seed_bench.cu`, RTX 5060 Ti `sm_120` + `LOP3.B32`):** `4,294,967,296` ($2^{32}$) hashes in `0.342 s` (`12.55 GH/s`) — standalone throughput benchmark (not a challenge or defense).
- **Turbo Multi-Challenge GPU (`crymeariver_turbo_challenges.cu`, RTX 5060 Ti `sm_120`):** `1,048,576 x 64-bit` CT `pow_mod` in `4.98 ms` (~`210M ops/sec`); 60-bit parallel Pollard's rho (`65,536` walks) in `44.23 ms`.
- **Turbo SHA-1 (`crymeariver_turbo_sha1.cu`, precomputed rounds 0–3):** `4,294,967,296` hashes in `0.352 s` (`12.19 GH/s`).

## Recent Architecture Upgrades (`v1.4+`)
- **Strict C++20 Build:** `crypto_kernels.cpp` compiles with `-O3 -march=native -std=c++20 -fopenmp -Wall -Wextra` with **0 warnings**, exporting `c_pow_mod64_ct`, `c_pow_mod64_vartime`, and OpenMP-parallel `c_batch_pow_mod64_omp` via `libcrypto_kernels.so`.
- **CUDA `c29_cayley_tensor_qubit.cu` (`lib_c29_cuda.so`):**
  - `CUDA_CHECK` error-checking macro on all CUDA runtime calls.
  - Collaborative `__shared__` $16\times 16$ tiling in `cayley_tile16_kernel`.
  - Warp-shuffle (`__shfl_down_sync`) device-side reduction in `grover_oracle_sum_kernel` + async `cudaStream_t` pipeline (`c_grover_run`).
- **Measured `make bench-gpu` Output:**
  - `batch_modexp`: `1,048,576 x 64-bit CT modexp` in **`4.91 ms`** (~213.6M modexp/s).
  - `C29` (`12q, native-cuda`): **`151.9 ms`** (`grover_p=0.9999`, `unitary_err=6.7e-16`, `clifford_ghz=64q`).
