<p align="center">
  <img src="assets/crymeariver_logo.jpg" alt="Crymeariver — Stratum Research Group" width="700" />
</p>

# Crymeariver

**Reproducible Cryptographic Weaknesses, Constant-Time C++20/CUDA Kernels & Hardening Workbench**  
*Developed and maintained by **Stratum Research Group**.*

[![CI](https://github.com/Stratum-Research-Group/crymeariver/actions/workflows/ci.yml/badge.svg)](https://github.com/Stratum-Research-Group/crymeariver/actions/workflows/ci.yml)
[![Pages](https://github.com/Stratum-Research-Group/crymeariver/actions/workflows/pages.yml/badge.svg)](https://stratum-research-group.github.io/crymeariver/)
[![Release](https://img.shields.io/github/v/release/Stratum-Research-Group/crymeariver?color=blue)](https://github.com/Stratum-Research-Group/crymeariver/releases)
[![Challenges](https://img.shields.io/badge/Challenges-1380%20(C1--C1380)-brightgreen.svg)](CHALLENGE_WEAKNESSES.md)
[![CT-ASM Gate](https://img.shields.io/badge/CT--ASM%20Gate-28%20symbols%20(0%20jcc)-blueviolet.svg)](CRYPTO_KERNELS.md)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![C++20](https://img.shields.io/badge/C%2B%2B-20%20%7C%20OpenMP%20%7C%20AVX2-00599C.svg)](CRYPTO_KERNELS.md)
[![CUDA](https://img.shields.io/badge/CUDA-sm__120-76B900.svg)](https://developer.nvidia.com/cuda-toolkit)
[![Organization](https://img.shields.io/badge/Owner-Stratum%20Research%20Group-black.svg)](https://github.com/Stratum-Research-Group/crymeariver)

**Crymeariver** (*Cry Me a River*) is an open-source cryptographic research, attack-reproduction, and hardening workbench created by **Nicholas Charles Mynhardt** (**Stratum Research Group**). Spanning **1380 challenges (`C1`–`C1380`: `851` attack reproductions, `529` guard/conformance models)** organized into **21 contiguous dependency-ordered family blocks** (`CLS`–`RET`, including **20 multi-stage exploit chains (`C1148`–`C1167`)**, **13 suite meta-gates (`C1168`–`C1180`)**, and **190 retained platform/identity/microarchitecture items (`C1181`–`C1370`)**) — it pairs real-world classical, lattice, post-quantum, zero-knowledge, FHE, MPC, side-channel, hardware, and protocol-level cryptographic failures and conformance models with bare-metal **C++20/OpenMP/AVX2** and **CUDA (`sm_120`)** kernels, automated **`objdump` branchless (`0 jcc` / ARM64) verification**, **`dudect` Welch's *t*-tests**, pure **Lean 4 formal proofs**, and verified mitigations.

---

## At a Glance (`v13.0.0`)

| Metric | Value | Verification Gate |
| :--- | :--- | :--- |
| **Total Challenges** | **1380** (`1377` Python + `3` SageMath, `851` attacks + `529` models, `11` categories, `20` multi-stage chains) | `challenges/registry.py` + `audit-depth` AST gate |
| **Milestone Meta-Gates** | **11** (`C860`, `C861`, `C862`, `C863`, `C864`, `C865`, `C866`, `C867`, `C868`, `C869`, `C870`) | Serial post-pool integrity & version sync |
| **Branchless C++20 CT Kernels** | **28** scalar `c_ct_*` symbols (`0 jcc`) + PQC `c_mlkem_barrett_reduce_ct` & `c_mldsa_montgomery_reduce_ct` + AVX2 SIMD | `crymeariver_cli.py verify-ct-asm` |
| **Lean 4 Formal Proofs** | **8** Lean 4 specs (`ConstantTimePrimitives`, `LatticeCryptoDefs`, `QuantumFactoringSpec`, `WordRAMComplexity`, `AnalyticNumberTheorySpec`, `ETHUncrossingSpec`, `NestedHypercubeCell`, `PvsNPDecomposition`) | `make lean-check` (`C314` pilot) |
| **Statistical Timing Tests** | **4** `dudect` Welch's *t*-test kernels (`pow_mod64`, `memcmp`, `sbox`, `pow_mod896`) | `crypto_kernels.cpp` + `kernels_ctypes.py` |
| **Full Parallel Fast Sweep** | `C1`–`C1370` (with `C236` & `C330` `--fast` support, `--seed 1337`) | `python3 challenges/run_all.py --fast --json` |
| **Interactive Dashboard** | Static dark-mode explorer + charts ([GitHub Pages](https://stratum-research-group.github.io/crymeariver/)) | `crymeariver_cli.py build-dashboard` |
| **Repo & Docs Hygiene** | `0` secret/PEM leaks, `1380/1380` IDs documented, `1377/1377` Python scripts `>= 2` non-constant asserts | `audit-repo`, `check-docs`, `audit-depth` |

---

## Scope & Research Principles

Crymeariver is built around four strict engineering principles:

1. **Reproducible Weaknesses Paired with Controls:**  
   Of the `851` `KIND = "attack"` files (`848` Python + `3` SageMath; registry `strength`: `17` vector-backed, `318` external-crypto-library-backed, `1045` stdlib/self-built), `audit-depth --exec` AST-verifies all `848/848` Python attack scripts for transitive crypto/vector provenance, `>= 5` loop iterations, and two arms (`848/848` pair a non-constant control-named `0`/`False`/`not` assertion alongside a positive attack assertion; `623` are seeded via `CRYMEARIVER_SEED` / `seeded_rng`), and executes every script in CI. The remaining `529` `KIND = "model"` scripts cover RFC/ACVP/Wycheproof conformance, C++20 CT-kernel equivalence, milestone gates, and guard/invariant predicates.
2. **Strict Target Boundaries:**  
   All demonstrations target **published historical factorizations** (RSA-896, RSA-250) or **locally generated, deterministic seeded keys, oracles, and fault models**. None of the scripts attack external systems or break properly generated, full-entropy RSA-3072, P-384, or FIPS 203/204/205 keys.
3. **Bare-Metal C++20 & GPU Acceleration:**  
   Compute-intensive primitives—Montgomery CIOS modular exponentiation (`__uint128_t`), 28 branchless `c_ct_*` scalar kernels, Kyber/ML-KEM Barrett reduction & NTT butterfly, Dilithium/ML-DSA reduction, table-free AES $\mathrm{GF}(2^8)$ multiplication, ChaCha20/SHA-256/Keccak CT steps, AVX2 SIMD S-box lookup, OpenMP bucketed line-sieving, and CUDA `sm_120` batched ModExp & $16\times 16$ Cayley tensor-cell kernels—are implemented in standalone C++20 and CUDA with Python `ctypes` bindings.
4. **Defense-in-Depth, PQC & Formal-Proof Provenance:**  
   Includes byte-for-byte NIST ACVP `keyGen` verification for ML-KEM (FIPS 203) and ML-DSA (FIPS 204), SLH-DSA (FIPS 205), RFC 6979/7748/8439/9180/9382/9420/9474 conformance checks, and Lean 4 formal-proof cross-references from [Stratum-Research-Group/0.LeanMathlibs_proofed](https://github.com/Stratum-Research-Group/0.LeanMathlibs_proofed).

---

## Workspace Layout

```text
crymeariver/
├── assets/                             # Project branding & visual assets
│   └── crymeariver_logo.jpg
├── challenges/                         # 1370-challenge suite (C1–C1370)
│   ├── _common.py                      # Deterministic seeded_rng, welch_t_statistic, interleaved_timing
│   ├── registry.py                     # Single-source-of-truth auto-discovery & phasing registry
│   ├── run_all.py                      # Parallel master runner (--jobs, --filter, --category, --junit, --sarif)
│   └── c336_c2a_verify.py ... c1167_chain_ai_dp_mpc_beacon_manipulation.py
├── crymeariver_cli.py                  # Unified CLI (run, list, profile, verify-ct-asm, audit-repo, check-docs, ...)
├── crypto_kernels.cpp                  # C++20/OpenMP/AVX2 CT kernels, dudect t-tests & Montgomery CIOS
├── kernels_ctypes.py                   # Python ctypes bindings for libcrypto_kernels.so
├── batch_modexp.cu                     # CUDA batched fixed-iteration pow_mod (sm_120)
├── c29_cayley_tensor_qubit.cu          # CUDA 16x16 Cayley tensor-cell state-vector kernel
├── tests/                              # Pytest suite, kernel unit tests & bundled ACVP fixtures
│   ├── test_all.py                       # Direct tests for 236/1367 modules (test_registry_smoke.py covers 1370/1370)
│   ├── test_kernels.py
│   └── fixtures/acvp/                  # Bundled FIPS 203/204 ACVP 3-vector sample subset
├── pqc_and_formal/                     # Post-quantum & side-channel verification helpers
├── .github/workflows/                  # CI (ci.yml) + automated tag-triggered GitHub Releases (release.yml)
├── Dockerfile                          # 2-stage slim reproducible container image
├── Makefile                            # Build, test, test-sanitizers (ASan+UBSan), verify-ct-asm, typecheck
├── CHALLENGE_WEAKNESSES.md             # Full 1370-challenge catalog, remediations & Lean 4 links
├── CRYPTO_KERNELS.md                   # C++20 & CUDA kernel architecture and benchmarks
├── PCA_REPORT.md                       # Side-channel & suite-wide 1370-challenge PCA + benchmark report
├── RESULTS.md / RESULTS.json           # Verbatim generated challenge suite results
├── dashboard.html                      # Interactive dark-mode 1370-challenge explorer (via build-dashboard)
├── CHANGELOG.md / CITATION.cff / SECURITY.md
└── README.md
```

---

## Setup, Build & Quick Start

### 1. Environment & C++20 Kernels
Requires **Python 3.10+**, `g++` (C++20 + OpenMP), and optionally CUDA `nvcc` and `sagemath`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# Optional lattice extras (for C5, C24):
# pip install -r requirements-extras.txt

# Build C++20 binary + shared library (libcrypto_kernels.so) & run native unit tests
make all && ./crypto_kernels
```

### 2. Run the 1370-Challenge Suite
```bash
# Full parallelized fast sweep (~9–10 min on 6 cores) regenerating RESULTS.md + RESULTS.json
python3 challenges/run_all.py --fast --json --summary --jobs 8 --seed 1337

# Filter by challenge ID or category
python3 challenges/run_all.py --filter c483 --no-write
python3 challenges/run_all.py --category pqc_lattice --jobs 4 --no-write

# Emit CI-ready JUnit XML and SARIF reports
python3 challenges/run_all.py --fast --jobs 8 --junit results.xml --sarif results.sarif --no-write
```

### 3. Unified CLI (`crymeariver_cli.py`) & Quality Gates
```bash
python3 crymeariver_cli.py doctor          # Check Python, g++, objdump, nvcc, sage, shared lib
python3 crymeariver_cli.py verify-ct-asm   # Verify all 28 scalar c_ct_* symbols have 0 jcc
python3 crymeariver_cli.py audit-repo      # Scan tracked files for secret/PEM leaks
python3 crymeariver_cli.py check-docs      # Verify all 1370 challenge IDs are documented
python3 crymeariver_cli.py list            # List challenges & category counts
python3 crymeariver_cli.py profile         # Profile slowest challenges from RESULTS.json
python3 crymeariver_cli.py bench-kernels   # Benchmark C++20 CT & SIMD kernels
python3 crymeariver_cli.py build-dashboard # Generate interactive dark-mode dashboard.html

# Sanitizers (ASan + UBSan) & static checks
make test-sanitizers
make check-results
```

### 4. Docker (2-Stage Slim Image)
```bash
docker build -t crymeariver:latest .
docker run --rm crymeariver:latest python3 crymeariver_cli.py verify-ct-asm
```

---

## Challenge Suite Architecture (`C1`–`C1370`)

### Category Breakdown (`challenges/registry.py`)

| Category | Count | Focus Areas |
| :--- | :---: | :--- |
| `general` | **23** | Suite meta-gates, integrity, and benchmarks |
| `symmetric_hash` | **325** | AES-GCM/SIV/OCB2/CBC/CTR/ECB/XTS, ChaCha20-Poly1305, Ascon, SipHash, SHA-2/3, Poseidon, Merkle–Damgård, HKDF, Argon2 |
| `rsa_factoring` | **157** | Wiener, Boneh–Durfee, Coppersmith, Hastad, Franklin–Reiter, Bellcore CRT, Bleichenbacher, Manger, Marvin, ROCA, Rabin, Williams $p+1$ |
| `ecc_dlog` | **174** | HNP/Minerva/Polynonce, Smart's anomalous curve, Pohlig–Hellman, Kangaroo, BSGS, invalid-curve/twist, Ed25519/Ed448, BLS, FROST, Schnorr |
| `ct_sidechannel` | **83** | 28 branchless C++20 CT kernels, `dudect` Welch's *t*-tests, Kocher timing, KyberSlash, Lucky13, CRIME/BREACH, ASCAD CPA/PCA, Cache/Spectre |
| `protocols_mpc` | **155** | TLS 1.3/0-RTT, SSH Terrapin, Noise, Signal X3DH/Double Ratchet, MLS TreeKEM, OPAQUE/SPAKE2, Shamir/Feldman VSS, SPDZ, Yao, OT, PSI |
| `pqc_lattice` | **131** | ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205), NTRU, Falcon, BIKE/HQC, McEliece, UOV, SQIsign, LWE/BKZ/Babai CVP |
| `exploit_chains` | **20** | Multi-stage exploit chains |
| `hardware_faults` | **30** | Faults, glitching, probing, hardware key extraction |
| `web3_supply_ai` | **190** | Retained out-of-book items (web, platform, identity, supply chain, TEE, microarch, AI) |
| `zk_verifiable` | **92** | Zero-knowledge proofs and verifiable computation |

### Contiguous Family Blocks (`C1`–`C1370`)

| Block | Count | Range | Tier Sub-Ranges | Domain |
| :--- | :---: | :--- | :--- | :--- |
| **`CLS`** | 21 | `C1`–`C21` | `easy`: `C15`, `medium`: `C1`–`C4`, `medium`: `C14`, `medium`: `C17`–`C18`, `medium`: `C20`–`C21`, `hard`: `C5`–`C11`, `hard`: `C13`, `hard`: `C16`, `advanced`: `C12`, `advanced`: `C19` | Classic ciphers (hand and mechanical systems) |
| **`BLK`** | 67 | `C22`–`C88` | `easy`: `C22`–`C23`, `easy`: `C82`–`C83`, `medium`: `C24`–`C45`, `medium`: `C68`, `medium`: `C71`, `medium`: `C75`, `medium`: `C78`–`C81`, `medium`: `C84`–`C85`, `medium`: `C88`, `hard`: `C46`–`C62`, `hard`: `C66`–`C67`, `hard`: `C69`, `hard`: `C73`–`C74`, `hard`: `C76`, `advanced`: `C63`–`C64`, `advanced`: `C70`, `advanced`: `C72`, `advanced`: `C86`–`C87`, `extra`: `C65`, `extra`: `C77` | Block ciphers, modes, tweakable, and FPE |
| **`STR`** | 36 | `C89`–`C124` | `easy`: `C89`–`C90`, `easy`: `C122`, `medium`: `C91`–`C102`, `medium`: `C118`, `medium`: `C121`, `medium`: `C123`, `hard`: `C103`–`C107`, `hard`: `C110`, `hard`: `C112`, `hard`: `C114`, `hard`: `C116`, `hard`: `C119`–`C120`, `hard`: `C124`, `advanced`: `C109`, `advanced`: `C111`, `advanced`: `C113`, `advanced`: `C115`, `advanced`: `C117`, `extra`: `C108` | Stream ciphers, ARX, and PRNG state recovery |
| **`HSH`** | 56 | `C125`–`C180` | `easy`: `C125`–`C130`, `easy`: `C173`, `easy`: `C178`–`C179`, `medium`: `C131`–`C156`, `medium`: `C172`, `medium`: `C176`–`C177`, `medium`: `C180`, `hard`: `C157`–`C162`, `hard`: `C167`–`C168`, `hard`: `C171`, `hard`: `C175`, `advanced`: `C164`–`C166`, `advanced`: `C169`, `advanced`: `C174`, `extra`: `C163`, `extra`: `C170` | Hash functions |
| **`MAC`** | 67 | `C181`–`C247` | `easy`: `C181`–`C188`, `easy`: `C238`–`C239`, `easy`: `C246`–`C247`, `medium`: `C189`–`C227`, `medium`: `C233`–`C234`, `medium`: `C236`–`C237`, `medium`: `C240`, `medium`: `C243`–`C244`, `hard`: `C228`–`C232`, `hard`: `C241`–`C242`, `hard`: `C245`, `advanced`: `C235` | MACs, KDFs, PRFs, commitments, token signature confusion |
| **`AEAD`** | 78 | `C248`–`C325` | `easy`: `C248`, `easy`: `C319`–`C320`, `easy`: `C323`, `medium`: `C249`–`C299`, `medium`: `C309`–`C310`, `medium`: `C312`–`C314`, `medium`: `C318`, `medium`: `C321`–`C322`, `medium`: `C325`, `hard`: `C300`–`C308`, `hard`: `C311`, `hard`: `C315`–`C316`, `hard`: `C324`, `advanced`: `C317` | Authenticated encryption, sponge, and nonce misuse |
| **`RSA`** | 116 | `C326`–`C441` | `easy`: `C326`–`C335`, `easy`: `C414`, `easy`: `C439`–`C440`, `medium`: `C336`–`C386`, `medium`: `C415`–`C417`, `medium`: `C419`, `medium`: `C421`, `medium`: `C424`, `medium`: `C435`, `medium`: `C441`, `hard`: `C387`–`C411`, `hard`: `C420`, `hard`: `C425`, `hard`: `C428`–`C429`, `hard`: `C434`, `hard`: `C436`, `advanced`: `C412`–`C413`, `advanced`: `C418`, `advanced`: `C422`, `advanced`: `C426`–`C427`, `advanced`: `C430`–`C433`, `advanced`: `C437`–`C438`, `extra`: `C423` | RSA and integer factorisation |
| **`COP`** | 41 | `C442`–`C482` | `easy`: `C442`–`C443`, `easy`: `C482`, `medium`: `C444`–`C448`, `medium`: `C465`–`C466`, `medium`: `C468`–`C469`, `medium`: `C472`, `medium`: `C479`–`C480`, `hard`: `C449`–`C456`, `hard`: `C464`, `hard`: `C467`, `hard`: `C475`–`C476`, `hard`: `C478`, `advanced`: `C457`–`C458`, `advanced`: `C463`, `advanced`: `C470`–`C471`, `advanced`: `C473`–`C474`, `advanced`: `C477`, `advanced`: `C481`, `extra`: `C459`–`C462` | Coppersmith, lattices on RSA, knapsacks, and HNP |
| **`ECC`** | 141 | `C483`–`C623` | `easy`: `C483`–`C495`, `easy`: `C600`, `easy`: `C605`–`C607`, `easy`: `C617`, `easy`: `C621`–`C622`, `medium`: `C496`–`C564`, `medium`: `C594`–`C595`, `medium`: `C599`, `medium`: `C601`, `medium`: `C604`, `medium`: `C608`–`C609`, `medium`: `C613`–`C614`, `medium`: `C616`, `medium`: `C618`–`C620`, `hard`: `C565`–`C588`, `hard`: `C593`, `hard`: `C602`, `hard`: `C610`–`C612`, `hard`: `C615`, `advanced`: `C589`–`C590`, `advanced`: `C592`, `advanced`: `C596`–`C597`, `advanced`: `C603`, `advanced`: `C623`, `extra`: `C591`, `extra`: `C598` | Elliptic curves, ECDLP, ECDSA, EdDSA, and DH |
| **`PAIR`** | 33 | `C624`–`C656` | `easy`: `C624`–`C629`, `easy`: `C652`, `easy`: `C654`, `medium`: `C630`–`C638`, `medium`: `C648`, `medium`: `C650`–`C651`, `medium`: `C653`, `medium`: `C655`–`C656`, `hard`: `C639`–`C642`, `hard`: `C645`–`C647`, `hard`: `C649`, `advanced`: `C644`, `extra`: `C643` | Pairings, isogenies, finite-field DLP, other groups |
| **`LAT`** | 103 | `C657`–`C759` | `easy`: `C657`–`C681`, `easy`: `C735`, `easy`: `C741`, `easy`: `C752`–`C753`, `medium`: `C682`–`C722`, `medium`: `C736`, `medium`: `C739`–`C740`, `medium`: `C746`–`C747`, `medium`: `C749`, `medium`: `C754`, `medium`: `C758`, `hard`: `C723`–`C724`, `hard`: `C727`–`C730`, `hard`: `C732`–`C733`, `hard`: `C738`, `hard`: `C744`–`C745`, `hard`: `C748`, `hard`: `C751`, `hard`: `C755`–`C756`, `advanced`: `C725`–`C726`, `advanced`: `C731`, `advanced`: `C734`, `advanced`: `C742`–`C743`, `advanced`: `C757`, `advanced`: `C759`, `extra`: `C737`, `extra`: `C750` | Lattices, LWE, RLWE, NTRU, KEMs, PQC signatures, FHE |
| **`CODE`** | 12 | `C760`–`C771` | `easy`: `C760`–`C761`, `medium`: `C762`, `medium`: `C768`, `medium`: `C771`, `hard`: `C764`, `hard`: `C766`–`C767`, `hard`: `C769`–`C770`, `advanced`: `C765`, `extra`: `C763` | Code-based and multivariate primitives |
| **`HBS`** | 16 | `C772`–`C787` | `easy`: `C772`–`C773`, `easy`: `C782`–`C784`, `medium`: `C774`–`C778`, `medium`: `C785`–`C787`, `hard`: `C779`–`C781` | Hash-based and stateful signatures |
| **`ZK`** | 92 | `C788`–`C879` | `easy`: `C788`–`C824`, `easy`: `C857`, `easy`: `C867`, `easy`: `C876`, `medium`: `C825`–`C851`, `medium`: `C858`, `medium`: `C862`, `medium`: `C866`, `medium`: `C868`, `medium`: `C873`–`C875`, `medium`: `C877`–`C878`, `hard`: `C852`–`C856`, `hard`: `C861`, `hard`: `C863`–`C865`, `hard`: `C869`, `hard`: `C871`, `hard`: `C879`, `advanced`: `C859`–`C860`, `advanced`: `C870`, `advanced`: `C872` | Zero-knowledge proofs and verifiable computation |
| **`MPC`** | 67 | `C880`–`C946` | `easy`: `C880`–`C885`, `easy`: `C940`, `medium`: `C886`–`C924`, `medium`: `C932`–`C934`, `medium`: `C936`–`C938`, `medium`: `C941`–`C942`, `medium`: `C944`–`C946`, `hard`: `C925`–`C929`, `hard`: `C931`, `hard`: `C935`, `hard`: `C939`, `advanced`: `C930`, `advanced`: `C943` | MPC, threshold signing, secret sharing, VDF, accumulators |
| **`PROT`** | 88 | `C947`–`C1034` | `easy`: `C947`–`C966`, `easy`: `C1030`–`C1031`, `easy`: `C1033`, `medium`: `C967`–`C1009`, `medium`: `C1020`–`C1021`, `medium`: `C1023`, `medium`: `C1025`–`C1029`, `medium`: `C1032`, `medium`: `C1034`, `hard`: `C1010`–`C1016`, `hard`: `C1018`, `hard`: `C1022`, `hard`: `C1024`, `advanced`: `C1017`, `advanced`: `C1019` | Protocol cryptanalysis (TLS, SSH, QUIC, Noise, HPKE, E2EE, PAKE) |
| **`SC`** | 83 | `C1035`–`C1117` | `easy`: `C1035`–`C1058`, `medium`: `C1059`–`C1108`, `medium`: `C1116`, `hard`: `C1109`–`C1113`, `hard`: `C1115`, `advanced`: `C1117`, `extra`: `C1114` | Side-channel and constant-time failures |
| **`HW`** | 30 | `C1118`–`C1147` | `medium`: `C1118`–`C1120`, `medium`: `C1147`, `hard`: `C1121`, `hard`: `C1144`–`C1145`, `advanced`: `C1122`–`C1141`, `advanced`: `C1146`, `extra`: `C1142`–`C1143` | Faults, glitching, probing, hardware key extraction |
| **`CHN`** | 20 | `C1148`–`C1167` | `extra`: `C1148`–`C1167` | Multi-stage exploit chains |
| **`META`** | 13 | `C1168`–`C1180` | `medium`: `C1168`–`C1180` | Suite meta-gates, integrity, and benchmarks |
| **`RET`** | 190 | `C1181`–`C1370` | `easy`: `C1181`–`C1285`, `medium`: `C1286`–`C1360`, `hard`: `C1361`–`C1368`, `advanced`: `C1369`, `extra`: `C1370` | Retained out-of-book items (web, platform, identity, supply chain, TEE, microarch, AI) |

For the complete 1370-challenge index with exact weakness descriptions, tiers, and mitigations, see [CHALLENGE_WEAKNESSES.md](CHALLENGE_WEAKNESSES.md), [PCA_REPORT.md](PCA_REPORT.md), and [RESULTS.md](RESULTS.md). For historical release-by-release milestones, see [CHANGELOG.md](CHANGELOG.md).

---

## C++20 Constant-Time Kernel Suite (`crypto_kernels.cpp`)

All **28 scalar `c_ct_*` symbols** in `libcrypto_kernels.so` are compiled with `-O3 -march=x86-64-v2 -std=c++20` and verified branchless (`0` conditional jump `jcc` instructions) via `objdump` in `crymeariver_cli.py verify-ct-asm` (and asserted in `C732`):

- **Scalar CT Primitives (16):** `c_ct_select_u64`, `c_ct_eq_u64`, `c_ct_lt_u64`, `c_ct_ge_u64`, `c_ct_zero_u64`, `c_ct_nonzero_u64`, `c_ct_min_u64`, `c_ct_max_u64`, `c_ct_clamp_u64`, `c_ct_abs_diff_u64`, `c_ct_sat_sub_u64`, `c_ct_cswap_u64`, `c_ct_add_mod64`, `c_ct_sub_mod64`, `c_ct_rotl64`, `c_ct_rotr64`
- **PQC / Lattice / ECC / Symmetric CT Kernels (12):** `c_ct_barrett_reduce_q3329`, `c_ct_kyber_ntt_butterfly`, `c_ct_reduce_q8380417`, `c_ct_gf256_mul`, `c_ct_chacha20_qr`, `c_ct_x25519_clamp_scalar`, `c_ct_parity_u64`, `c_ct_abs_i64`, `c_ct_sha256_round_step`, `c_ct_keccak_chi_row`, `c_ct_bitrev64`, `c_ct_cneg_mod64`
- **Buffer, SIMD & Statistical Timing Kernels:** `c_ct_secure_zeroize` (volatile + compiler memory barrier anti-DSE), `c_ct_cmov_bytes`, `c_ct_sbox_lookup_simd` (AVX2), and 4 `dudect` Welch's *t*-test harnesses (`c_dudect_pow_mod64_t`, `c_dudect_memcmp_t`, `c_dudect_sbox_t`, `c_dudect_pow_mod896_t`).

---

## Observed Benchmarks (Ryzen 5 7600X + RTX 5060 Ti)

| Component | Workload | Measured Time |
| :--- | :--- | :--- |
| `crypto_kernels.cpp` | `bucketed_sieve_omp` (1M elements, 95 primes) | `2.49 ms` |
| `batch_modexp.cu` | `1,048,576 x 64-bit` CT `pow_mod` (RTX 5060 Ti) | `146.95 ms` |
| `nist_seed_bench.cu` | `4,294,967,296` ($2^{32}$) SHA-1 hashes (`sm_120`, `LOP3.B32`, RTX 5060 Ti) | `0.342 s` (`12.55 GH/s`) |
| `nist_seed_bench.cpp` | `20,000,000` SHA-1 hashes (Ryzen 5 7600X OpenMP) | `0.916 s` (`21.84 MH/s`) |
| `challenges/run_all.py` | Full 1370-challenge fast sweep (`--jobs 8 --seed 1337`) | `~9–10 min` (`--fast --jobs 6`) |
| `p384_hnp_challenge.py` | 22x22 Decimal-GSO LLL (32-bit MSB bias) | `~80–95 s per recovery` |
| `rsa896_3k3_challenges.py` | RSA-3072 keygen / shared-prime `gcd` / Wiener | `5–110+ s (random)` / `0.0145 ms` / `0.12 ms` |
| `exponential_bypass_methods.py` | Shor QFT (`N=15`) / Smooth-Relation Sieve (35-bit) | `3.27 ms` / `49.68 ms` |

---

## CI/CD & Release Automation

- **Continuous Integration (`.github/workflows/ci.yml`):** Runs Python 3.10+ dependency checks, `ruff` linting, C++20 kernel builds + ASan/UBSan sanitizers, `verify-ct-asm` (`28` symbols `0 jcc`), `pytest`, `challenges/run_all.py --fast --jobs 8`, `audit-repo`, `check-docs`, and a dedicated `sagemath/sagemath:latest` container job.
- **Automated Releases (`.github/workflows/release.yml`):** Pushing any `v*.*.*` tag automatically builds and publishes a GitHub Release with `RESULTS.md` and `RESULTS.json` attached.

---

## Documentation, Security & Citation

- [CHALLENGE_WEAKNESSES.md](CHALLENGE_WEAKNESSES.md) — Complete 1370-challenge catalog, mitigations & Lean 4 cross-references
- [PCA_REPORT.md](PCA_REPORT.md) — Side-channel & suite-wide 1370-challenge PCA + benchmark report
- [docs/ZK_AND_VERIFIABLE_COMPUTATION.md](docs/ZK_AND_VERIFIABLE_COMPUTATION.md) — Zero-Knowledge proofs, R1CS, FRI, STARK AIR, LogUp & Frozen Heart deep dive
- [docs/PQC_AND_QUANTUM.md](docs/PQC_AND_QUANTUM.md) — NIST FIPS 203/204/205, UOV, NTRU, LWE, Shor, Grover & Simon deep dive
- [docs/HARDWARE_AND_SIDECHANNELS.md](docs/HARDWARE_AND_SIDECHANNELS.md) — AES DFA, Ed25519 faults, Hertzbleed DVFS, masked glitches & 2nd-order CPA
- [docs/MPC_THRESHOLD_FHE.md](docs/MPC_THRESHOLD_FHE.md) — BitForge, MuSig2/FROST, CKKS IND-CPA$^D$, OT, PSI-CA & SPDZ deep dive
- [docs/E2EE_AND_IDENTITY.md](docs/E2EE_AND_IDENTITY.md) — MLS TreeKEM, PQXDH X-Wing, WebAuthn, OAuth2 PKCE, OPAQUE, ASN.1, X.509 & PKCS#11
- [docs/EXPLOIT_CHAINS.md](docs/EXPLOIT_CHAINS.md) — All 20 multi-stage exploit chains (`C631`–`C650`) with defense-in-depth proofs
- [docs/SYMMETRIC_AEAD_AND_HASH.md](docs/SYMMETRIC_AEAD_AND_HASH.md) — AES-GCM/SIV/CBC/ECB/XTS, RC4, LFSR, MT19937, SHA-256 length-extension & herding
- [docs/ECC_DLOG_AND_PAIRINGS.md](docs/ECC_DLOG_AND_PAIRINGS.md) — ECDSA nonce reuse/HNP/LadderLeak/Minerva, Pohlig–Hellman, invalid-curve & Smart's attack
- [docs/TLS_SSH_QUIC_AND_TRANSPORT.md](docs/TLS_SSH_QUIC_AND_TRANSPORT.md) — Bleichenbacher/DROWN, TLS 1.3 0-RTT, SSH Terrapin, QUIC/DTLS/QPACK, BLE KNOB & WPA2/3
- [docs/WEB3_SUPPLY_CHAIN_AND_AI_PRIVACY.md](docs/WEB3_SUPPLY_CHAIN_AND_AI_PRIVACY.md) — EVM `ecrecover`/EIP-712/Permit, Sigstore/TUF, Mironov DP, FL DLG & beacons
- [docs/RSA_FACTORING_AND_LATTICES.md](docs/RSA_FACTORING_AND_LATTICES.md) — RSA-896/250, Batch GCD, Wiener, Boneh–Durfee, Coppersmith, Hastad, Franklin–Reiter & Bleichenbacher
- [docs/FORMAL_VERIFICATION_AND_CT_ASM.md](docs/FORMAL_VERIFICATION_AND_CT_ASM.md) — Lean 4 core proofs, 28-symbol `0 jcc` CT-ASM gate, ASan/UBSan & `dudect`
- [docs/BENCHMARKS_AND_PROFILING.md](docs/BENCHMARKS_AND_PROFILING.md) — 3-phase parallel runner, CPU/CUDA `sm_120` throughput, `profile`, `diff-results` & dashboard
- [docs/REFERENCES_AND_CITATIONS.md](docs/REFERENCES_AND_CITATIONS.md) — Primary-source academic papers, NIST FIPS, IETF RFCs & CVE bibliography (`C1`–`C665`)
- [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md) — Formal adversary classes (A1–A6) mapped across all 11 categories (`C1`–`C700`)
- [docs/GLOSSARY.md](docs/GLOSSARY.md) — Concise cryptographic & security engineering glossary
- [docs/FAQ.md](docs/FAQ.md) — Frequently asked questions for researchers & artifact evaluators
- [docs/CURRICULUM_TRACKS.md](docs/CURRICULUM_TRACKS.md) — 4 hands-on learning tracks (Applied Crypto 101, PQC Migration, ZK/Web3 Auditing, Hardware/CT)
- [eval/README.md](eval/README.md) — `Crymeariver-Eval` stratified 33-challenge AI/agent auditing benchmark
- [docs/CVE_INDEX.md](docs/CVE_INDEX.md) & [cves.json](cves.json) — Searchable cryptographic CVE knowledge base (`CVE-2016-0800`–`CVE-2023-48795`)
- [docs/WASM_SANDBOX.md](docs/WASM_SANDBOX.md) & [action.yml](action.yml) — WebAssembly build, Rust `no_std` CT parity & reusable GitHub Action (`x86-64` / `ARM64` / `RISC-V`)
- [REPRODUCIBILITY.md](REPRODUCIBILITY.md) — USENIX/CCS Artifact Evaluation guide, Docker reproduction & Zenodo DOI archival
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — Responsible research & community standards
- [CRYPTO_KERNELS.md](CRYPTO_KERNELS.md) — C++20 & CUDA kernel architecture and benchmarks
- [RESULTS.md](RESULTS.md) / [RESULTS.json](RESULTS.json) — Verbatim generated challenge suite results
- [PCA_REPORT.md](PCA_REPORT.md) — Synthetic PCA & real `ASCAD.h5` side-channel evaluation report
- [SECURITY.md](SECURITY.md) — Target boundaries & responsible disclosure policy
- [CHANGELOG.md](CHANGELOG.md) — Full release history (`v1.0.0` → `v10.0.0`)
- [CITATION.cff](CITATION.cff) — Academic citation metadata
