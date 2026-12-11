# Frequently Asked Questions (FAQ)

### 1. Why does `run_all.py` use `--seed 1337`?
All randomized challenges use deterministic seeded PRNGs (`seeded_rng(N)` in `challenges/_common.py`) so every run, CI build, and artifact evaluation reproduces identical results byte-for-byte.

### 2. Why are 2 challenges skipped in `--fast` mode (`SKIP=2`)?
`c338_batch_gcd.py` (10,000-modulus Batch GCD tree) and `c460_coppersmith.sage` (full SageMath Coppersmith sweep) are intentionally skipped in `--fast` mode to keep the 1060-challenge sweep under ~30–55 seconds. Both run and pass in full mode (`python3 challenges/run_all.py` without `--fast`).

### 3. How does `verify-ct-asm` guarantee branchless constant-time C++20 code?
`python3 crymeariver_cli.py verify-ct-asm` disassembles all 28 `extern "C" __attribute__((noinline))` scalar `c_ct_*` symbols in `libcrypto_kernels.so` with `objdump -d` and asserts **0 conditional jumps (`0 jcc` on x86-64; `0 b.cond/cbz/cbnz/tbz/tbnz` on ARM64)**.

### 4. Do any challenges attack real external servers or production keys?
**No.** Every script targets either published historical factorizations (RSA-896, RSA-250) or locally generated, ephemeral, seeded keys and oracles. See `SECURITY.md` and `docs/THREAT_MODEL.md`.

### 5. Do I need SageMath, CUDA, or Lean 4 installed?
- **Required:** Python 3.10+, `g++` (C++20 + OpenMP), and `binutils` (`objdump`).
- **Optional:** `sagemath` (for `C330`, `C332`, `C328`), `nvcc` (for `batch_modexp.cu` / `c683_cayley_tensor_qubit.cu`), and `lean` (for `pqc_and_formal/ConstantTimePrimitives.lean`). Or run everything zero-setup via `docker build -t crymeariver .`.
