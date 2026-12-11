# Artifact Evaluation & Reproducibility Guide (`crymeariver`)

> **Target Standard:** USENIX Security / ACM CCS / IEEE S&P Artifact Evaluation (Available, Functional, Reproduced).  
> **Repository:** `https://github.com/Stratum-Research-Group/crymeariver`  
> **Latest Release:** `v12.0.0` (1060 challenges, 11 categories, 28 branchless CT-ASM kernels, pure Lean 4 proofs).

---

## 1. Reference Hardware & Software Environment
- **CPU:** AMD Ryzen 5 7600X (6C/12T, x86-64 AVX2)
- **GPU (optional, for CUDA kernels):** NVIDIA RTX 5060 Ti (`sm_120`, CUDA 12.x)
- **OS:** Linux (Ubuntu 22.04 / Arch Linux / `python:3.10-slim` Docker container)
- **Toolchains:** Python 3.10+, `g++` (C++20 + OpenMP), `binutils` (`objdump`), optional `sagemath`, `lean` (Lean 4 stable), `nvcc`

---

## 2. One-Command Docker Reproduction (Zero Host Setup)

```bash
docker build -t crymeariver:ae .
docker run --rm crymeariver:ae python3 crymeariver_cli.py verify-ct-asm
docker run --rm crymeariver:ae python3 crymeariver_cli.py verify-all
docker run --rm crymeariver:ae python3 challenges/run_all.py --fast --json --summary --jobs 4 --seed 1337
```

---

## 3. Native Reproduction & Claims Checklist

| Claim | Verification Command | Expected Outcome |
| :--- | :--- | :--- |
| **700 Challenges (`C1`–`C700`), `0 FAIL`** | `python3 challenges/run_all.py --fast --json --summary --jobs 8 --seed 1337` | `OK=718, SKIP=3, FAIL=0` (~82s on 8 cores) |
| **28 Branchless C++20 CT Kernels (`0 jcc`)** | `make all && python3 crymeariver_cli.py verify-ct-asm` | `CT ASM GATE PASS: 28 scalar c_ct_* symbols verified branchless (0 jcc)` |
| **Memory Safety (ASan + UBSan)** | `make test-sanitizers` | Exit `0`, 0 sanitizer findings |
| **Pure Lean 4 Formal Proofs** | `lean pqc_and_formal/ConstantTimePrimitives.lean` | Exit `0`, `0 sorry`, `0 admit`, `0 axiom` |
| **Differential & TVLA (`|t| < 4.5`)** | `python3 tests/test_differential.py` | `test_differential: ALL PASS` |
| **Suite-Wide PCA (`> 40σ` vs. null)** | `python3 challenges/c858_suite_pca_telemetry.py` | `PC1 > 0.35`, strictly above shuffled control |
| **Repo Hygiene, Docs & Depth** | `python3 crymeariver_cli.py verify-all && python3 crymeariver_cli.py audit-depth` | `VERIFY-ALL PASS` & `AUDIT-DEPTH PASS` |

---

## 4. Archival Citation & Zenodo DOI
To archive a release on Zenodo and mint a persistent DOI:
1. Enable `Stratum-Research-Group/crymeariver` in [Zenodo GitHub Integration](https://zenodo.org/account/settings/github/).
2. Publish a GitHub Release for tag `v12.0.0` (automatically built by `.github/workflows/release.yml`).
3. Copy the minted Zenodo DOI into `CITATION.cff` (`doi: "10.5281/zenodo.<id>"`).
