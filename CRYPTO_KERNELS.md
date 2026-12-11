# C++20 & CUDA Cryptographic Kernels (`crypto_kernels.cpp`)

[crypto_kernels.cpp](crypto_kernels.cpp) implements a standalone **C++20** (`-O3 -march=native -std=c++20 -fopenmp -Wall -Wextra`) and **CUDA (`sm_120`)** cryptographic kernel suite with Python `ctypes` bindings in [kernels_ctypes.py](kernels_ctypes.py), compiled into the portable shared library `libcrypto_kernels.so` (`-march=x86-64-v2`).

---

## 1. Branchless Constant-Time Assembly Gate (`28` Scalar Symbols, `0 jcc`)

Every scalar `c_ct_*` symbol below is compiled with `-O3 -march=x86-64-v2 -std=c++20` and **automatically verified branchless (`0` conditional jump `jcc` instructions)** via `objdump` in `python3 crymeariver_cli.py verify-ct-asm` and `C732` (`challenges/c732_ct_asm_expanded_symbol_gate.py`):

| Family | Exported `extern "C"` Symbols (`0 jcc` Verified) | Purpose |
| :--- | :--- | :--- |
| **64-bit Selection & Comparison (10)** | `c_ct_select_u64`, `c_ct_eq_u64`, `c_ct_lt_u64`, `c_ct_ge_u64`, `c_ct_zero_u64`, `c_ct_nonzero_u64`, `c_ct_min_u64`, `c_ct_max_u64`, `c_ct_clamp_u64`, `c_ct_cswap_u64` | Branchless conditional selection, bounds clamping (Spectre-v1), and Montgomery-ladder swaps |
| **64-bit Arithmetic & Bitwise (6)** | `c_ct_add_mod64`, `c_ct_sub_mod64`, `c_ct_abs_diff_u64`, `c_ct_sat_sub_u64`, `c_ct_rotl64`, `c_ct_rotr64` | Constant-time modular add/sub, saturating subtraction, and ARX rotations |
| **PQC / Lattice — ML-KEM & ML-DSA (3)** | `c_ct_barrett_reduce_q3329`, `c_ct_kyber_ntt_butterfly`, `c_ct_reduce_q8380417` | Branchless Kyber ($q=3329$) Barrett reduction & Cooley–Tukey NTT butterfly (`C777`, `C780`); Dilithium ($q=8380417$) reduction (`C781`) |
| **Symmetric & Hash Primitives (4)** | `c_ct_gf256_mul`, `c_ct_chacha20_qr`, `c_ct_sha256_round_step`, `c_ct_keccak_chi_row` | Table-free AES $\mathrm{GF}(2^8)$ multiply (`C782`), RFC 8439 ChaCha20 QR (`C783`), FIPS 180-4 SHA-256 round (`C788`), FIPS 202 Keccak $\chi$ row (`C789`) |
| **ECC / NTT / Code-Based Helpers (5)** | `c_ct_x25519_clamp_scalar`, `c_ct_cneg_mod64`, `c_ct_parity_u64`, `c_ct_abs_i64`, `c_ct_bitrev64` | RFC 7748 X25519 scalar clamping (`C784`), ECC/Taproot conditional negation (`C791`), 64-bit XOR-fold parity (`C786`), signed `abs` (`C787`), NTT bit-reversal (`C790`) |

---

## 2. Buffer, AVX2 SIMD & Anti-DSE Memory Kernels

- **Compiler-Safe Secure Zeroization (`c_ct_secure_zeroize` / `c_ct_memzero`):** Uses `volatile uint8_t*` stores + compiler memory barrier (`asm volatile("" ::: "memory")`) so `-O3` dead-store elimination cannot elide key wiping (`C778`).
- **Masked Byte-Array Conditional Copy (`c_ct_cmov_bytes`):** Branchless `dst[i] = (src[i] & mask) | (dst[i] & ~mask)` for Fujisaki–Okamoto implicit-rejection key selection (`C785`, `C795`).
- **AVX2 SIMD Constant-Time S-Box (`c_ct_sbox_lookup_simd`):** Vectorized 256-byte table scan immune to cache-timing (`C757`, `C798`).
- **Constant-Time Memory Compare (`c_memcmp_ct`):** Full-length XOR accumulation (`C808`).

---

## 3. Statistical Timing Verification (`dudect` Welch's *t*-Tests)

To guard against compiler regressions and microarchitectural timing leaks, `crypto_kernels.cpp` embeds four `__attribute__((noinline))` `dudect`-style Welch's *t*-test harnesses (using `volatile` inputs so `-O3` cannot constant-fold fixed operands):

- `c_dudect_pow_mod64_t` — Fixed-iteration 64-bit modular exponentiation
- `c_dudect_memcmp_t` — Constant-time byte-array comparison
- `c_dudect_sbox_t` — Constant-time 256-byte S-box lookup
- `c_dudect_pow_mod896_t` — 14-limb (896-bit) Montgomery CIOS modular exponentiation

---

## 4. High-Performance Number-Theoretic & CUDA Kernels

1. **Multi-Limb Montgomery CIOS (`mont_mul<K>`):** Parameterized `uint64_t[K]` limb arithmetic (`K=14` / 896-bit, scalable to `K=48` / 3072-bit) with branchless `cswap` and `sub_mod`.
2. **L1-Bucketed OpenMP Line Sieve (`bucketed_sieve_omp`):** 32 KiB cache-friendly bucketed sieving parallelized with `#pragma omp parallel for` (`1,048,576` elements in `2.49–6.86 ms`).
3. **Tonelli–Shanks Modular Square Roots (`tonelli_shanks`):** Computes $x^2 \equiv n \pmod p$ for Quadratic Sieve / GNFS factor-base offsets.
4. **RSA-CRT Decryption with Bellcore Fault Guard (`rsa_crt_decrypt_verified`):** Garner recombination guarded by `pow_mod64_ct(m, e, N) == ct % N`.
5. **GF(2) Packed Linear Algebra (`gf2_rank_packed`):** 64-bit word-packed Gaussian elimination over $\mathbb{F}_2$.
6. **P-384 6-Limb Jacobian Arithmetic (`JacobianP384`):** 144-byte `(X, Y, Z)` over `BigInt<6>` with `ec_dbl_p384_mont`.
7. **CUDA `sm_120` Kernels (`batch_modexp.cu`, `c487_cayley_tensor_qubit.cu`):**
   - `CUDA_CHECK` error-checking macro on all CUDA runtime calls.
   - Collaborative `__shared__` $16\times 16$ tiling in `cayley_tile16_kernel` + warp-shuffle (`__shfl_down_sync`) reduction in `grover_oracle_sum_kernel`.

---

## 5. Build, Sanitizers & Verification

```bash
# Build native binary + portable shared library (0 warnings)
make clean && make all && ./crypto_kernels

# Verify Python ctypes bindings & unit tests
python3 kernels_ctypes.py
pytest -q tests/test_kernels.py

# Verify all 28 scalar c_ct_* symbols compile with 0 jcc
python3 crymeariver_cli.py verify-ct-asm

# Run AddressSanitizer + UndefinedBehaviorSanitizer
make test-sanitizers
```

---

## 6. Observed CPU vs. GPU Benchmarks (Ryzen 5 7600X + RTX 5060 Ti)

| Kernel / Target | Workload | Measured Time / Throughput |
| :--- | :--- | :--- |
| `bucketed_sieve_omp` (CPU OpenMP) | `1,048,576` elements, 95 primes | `2.49 ms` |
| `pow_mod64_ct` (CPU single-thread) | `200,000` 64-bit modexp ops | `68.64 ms` (`~2.91M ops/s`) |
| `batch_modexp.cu` (RTX 5060 Ti) | `1,048,576` 64-bit CT modexp ops | `4.91 ms` (`~213.6M ops/s`) |
| `nist_seed_bench.cpp` (CPU OpenMP) | `20,000,000` SHA-1 hashes | `0.916 s` (`21.84 MH/s`) |
| `nist_seed_bench.cu` (RTX 5060 Ti `sm_120`) | `4,294,967,296` ($2^{32}$) SHA-1 hashes (`LOP3.B32`) | `0.342 s` (`12.55 GH/s`) |
| `c487_cayley_tensor_qubit.cu` (CUDA) | 12-qubit Grover + 64-qubit Clifford GHZ | `151.9 ms` (`grover_p=0.9999`) |
