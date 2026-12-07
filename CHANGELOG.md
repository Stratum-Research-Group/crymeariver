# Changelog

## `crymeariver` Milestones
- **Initial Suite:** Added P-384 ECDSA HNP LLL solver (`p384_hnp_challenge.py`), RSA-896 / RSA-3072 demos (`rsa896_3k3_challenges.py`), residual hardening (`residual_attacks_and_solutions.py`), and write-ups.
- **Review & PCA:** Addressed review feedback (relative links, 3-trial HNP, Python 3.10+ notes, `README.md`, `requirements.txt`) and added pure-Python PCA side-channel analysis (`pca_analysis.py`).
- **Proper Challenges & Hardening:** Added `C1`–`C24` (`challenges/`), `fpylll` BKZ-20 (`P-384 b=8`, `LWE n=20..40`), SageMath Coppersmith (`C7`, `beta=0.5`), ASCAD 1st/2nd-order CPA & PCA-Template (`C11`), `mlkem_keycheck` (`C13`), `RESULTS.md`, `pqc_and_formal/`, and renamed repo to `crymeariver`.

## [1.0.0] - 2026-12-07
### Added
- Complete `C1`–`C31` challenge suite with zero `[SKIP]` rows in `RESULTS.md`, including:
  - `C12` state-vector FFT QFT period-finding (`N=143`)
  - `C13` byte-for-byte FIPS 203/204 ACVP `keyGen` (`kyber-py`/`dilithium-py`) + bundled `tests/fixtures/acvp/`
  - `C24` Paper 3 LWE Dual Attack (`43/50` vs `4/50` uniform control)
  - `C26` Boneh–Durfee small-$d$ lattice recovery (`3/3` at $\delta=0.27$, `0/3` control)
  - `C27` Kocher timing attack + C++ `c_pow_mod64_ct` / `c_pow_mod64_vartime` kernels
  - `C28` ECDSA P-256 LCG nonce recovery via `fpylll` LLL + CSPRNG control
  - `C29` Cayley-unitary $16\times 16$ tensor-cell qubit simulator with native CUDA (`lib_c29_cuda.so`), OOM guard, E8/Leech lattice quantization, `Q8.8` drift horizon, symplectic invariants, and 64-qubit Clifford stabilizer tableau
  - `C30` Babai Nearest Plane CVP + LLL orthogonality defect & `C31` LWE-to-CVP reduction
- Parallel `challenges/run_all.py` with `--json` output, whole-repo `ruff` linting, Python 3.10 + SageMath GitHub Actions CI, and Lean 4 formal-proof cross-references (`0.LeanMathlibs_proofed` & `google-deepmind/formal-papers`).
