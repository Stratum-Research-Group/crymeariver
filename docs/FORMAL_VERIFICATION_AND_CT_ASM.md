# Formal Verification (Lean 4) & Constant-Time Assembly Gate Deep Dive

> **Scope:** Machine-checked Lean 4 proofs (`pqc_and_formal/`), automated `objdump` branchless (`0 jcc`) verification across 28 C++20 scalar kernels, ASan/UBSan sanitizers, `dudect` Welch's *t*-tests, and CI enforcement.

---

## 1. Pure Lean 4 Formal Verification (`pqc_and_formal/`)
- **`pqc_and_formal/ConstantTimePrimitives.lean`:** Zero external dependencies, zero `sorry`/`admit`/`axiom`, compiled directly by `lean` in GitHub Actions (`.github/workflows/ci.yml` `lean-check` job):
  - `ctSelect_false`, `ctSelect_true`, `ctSelect_idempotent` — exact branchless selection semantics.
  - `ctSwap_false`, `ctSwap_true`, `ctSwap_involutive` — conditional swap involution (`ctSwap (ctSwap p c) c = p`).
  - `ctClamp_bounds` — proves `lo <= hi -> lo <= ctClamp x lo hi /\ ctClamp x lo hi <= hi`.
  - `kyber_mod_lt` — proves canonical ML-KEM (`q = 3329`) residue range `a % 3329 < 3329`.
  - `shamirReconstruct2_correct` — proves exact 2-of-$n$ Shamir Lagrange reconstruction `2*(s + a) - (s + 2*a) = s`.
- **Additional Formal Specs:** `ETHUncrossingSpec.lean`, `NestedHypercubeCell.lean`, and `PvsNPDecomposition.lean` (cross-referenced with `Stratum-Research-Group/0.LeanMathlibs_proofed`).

---

## 2. Automated Branchless CT-ASM Gate (`verify-ct-asm`)
- **Mechanism:** `python3 crymeariver_cli.py verify-ct-asm` disassembles `libcrypto_kernels.so` with `objdump -d` and asserts **zero conditional jump instructions (`0 jcc`)** inside all **28** `extern "C" __attribute__((noinline))` scalar `c_ct_*` symbols (covering `select`, `cswap`, `eq`, `lt`, `ge`, `zero`, `nonzero`, `min`, `max`, `clamp`, `rotl`, `rotr`, `bswap`, `popcount`, `clz`, `ctz`, `abs_diff`, `sat_sub`, `parity`, `abs_i64`, `bitrev64`, `cneg_mod64`, `barrett_reduce_q3329`, `kyber_ntt_butterfly`, `reduce_q8380417`, `gf256_mul`, `chacha20_qr`, `sha256_round_step`, `keccak_chi_row`).
- **Memory Safety & Timing:**
  - `make test-sanitizers` compiles `crypto_kernels.cpp` with `-fsanitize=address,undefined` and runs all native unit tests + `dudect` Welch's *t*-tests (`|t|` checked against statistical leakage threshold).
  - `tests/test_kernels.py` validates all 28 CT kernels via `kernels_ctypes.py` against Python mathematical reference implementations over boundary values (`0`, `1`, `2^63-1`, `2^63`, `2^64-1`) and RFC 8439 test vectors.

---

## 3. Reproducible Commands

```bash
lean pqc_and_formal/ConstantTimePrimitives.lean
make all && python3 crymeariver_cli.py verify-ct-asm
make test-sanitizers
python3 tests/test_kernels.py
```
