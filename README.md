<p align="center">
  <img src="assets/crymeariver_logo.jpg" alt="Crymeariver — Stratum Research Group" width="700" />
</p>

# Crymeariver

**Reproducible Cryptographic Weaknesses, Constant-Time C++20/CUDA Kernels & Hardening Workbench**  
*Developed and maintained by **Stratum Research Group**.*

[![CI](https://github.com/Stratum-Research-Group/crymeariver/actions/workflows/ci.yml/badge.svg)](https://github.com/Stratum-Research-Group/crymeariver/actions/workflows/ci.yml)
[![Pages](https://github.com/Stratum-Research-Group/crymeariver/actions/workflows/pages.yml/badge.svg)](https://stratum-research-group.github.io/crymeariver/)
[![Release](https://img.shields.io/github/v/release/Stratum-Research-Group/crymeariver?color=blue)](https://github.com/Stratum-Research-Group/crymeariver/releases)
[![Challenges](https://img.shields.io/badge/Challenges-754%20(C1--C754)-brightgreen.svg)](CHALLENGE_WEAKNESSES.md)
[![CT-ASM Gate](https://img.shields.io/badge/CT--ASM%20Gate-28%20symbols%20(0%20jcc)-blueviolet.svg)](CRYPTO_KERNELS.md)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![C++20](https://img.shields.io/badge/C%2B%2B-20%20%7C%20OpenMP%20%7C%20AVX2-00599C.svg)](CRYPTO_KERNELS.md)
[![CUDA](https://img.shields.io/badge/CUDA-sm__120-76B900.svg)](https://developer.nvidia.com/cuda-toolkit)
[![Organization](https://img.shields.io/badge/Owner-Stratum%20Research%20Group-black.svg)](https://github.com/Stratum-Research-Group/crymeariver)

**Crymeariver** (*Cry Me a River*) is an open-source cryptographic research, attack-reproduction, and hardening workbench created by **Nicholas Charles Mynhardt** (**Stratum Research Group**). Spanning **754 challenges (`C1`–`C754`: `300` attack reproductions, `454` models)** across **11 categories** — including **30 frontier challenges (`C601`–`C630`)**, **20 multi-stage exploit chains (`C631`–`C650`)**, **50 Wycheproof/RFC/TEE/ZK conformance challenges (`C651`–`C700`)**, and **50 next-generation PQC/ZK/MPC/Hardware/Agentic items (`C701`–`C750`)** — it pairs real-world classical, lattice, post-quantum, zero-knowledge, FHE, MPC, side-channel, hardware, and protocol-level cryptographic failures and conformance models with bare-metal **C++20/OpenMP/AVX2** and **CUDA (`sm_120`)** kernels, automated **`objdump` branchless (`0 jcc` / ARM64) verification**, **`dudect` Welch's *t*-tests**, pure **Lean 4 formal proofs**, and verified mitigations.

---

## At a Glance (`v12.0.0`)

| Metric | Value | Verification Gate |
| :--- | :--- | :--- |
| **Total Challenges** | **754** (`751` Python + `3` SageMath, `300` attacks + `454` models, `11` categories, `20` multi-stage chains) | `challenges/registry.py` + `audit-depth` AST gate |
| **Milestone Meta-Gates** | **10** (`C100`, `C200`, `C250`, `C300`, `C350`, `C400`, `C500`, `C550`, `C600`, `C700`) | Serial post-pool integrity & version sync |
| **Branchless C++20 CT Kernels** | **28** scalar `c_ct_*` symbols (`0 jcc`) + PQC `c_mlkem_barrett_reduce_ct` & `c_mldsa_montgomery_reduce_ct` + AVX2 SIMD | `crymeariver_cli.py verify-ct-asm` |
| **Lean 4 Formal Proofs** | **5** standalone pure Lean 4 specs (`ConstantTimePrimitives`, `LatticeCryptoDefs`, `QuantumFactoringSpec`, `WordRAMComplexity`, `AnalyticNumberTheorySpec`) | `make lean-check` (`C13` pilot) |
| **Statistical Timing Tests** | **4** `dudect` Welch's *t*-test kernels (`pow_mod64`, `memcmp`, `sbox`, `pow_mod896`) | `crypto_kernels.cpp` + `kernels_ctypes.py` |
| **Full Parallel Fast Sweep** | `C1`–`C750` (with `C3` & `C7` `--fast` support, `--seed 1337`) | `python3 challenges/run_all.py --fast --json` |
| **Interactive Dashboard** | Static dark-mode explorer + charts ([GitHub Pages](https://stratum-research-group.github.io/crymeariver/)) | `crymeariver_cli.py build-dashboard` |
| **Repo & Docs Hygiene** | `0` secret/PEM leaks, `754/754` IDs documented, `751/751` Python scripts `>= 2` non-constant asserts | `audit-repo`, `check-docs`, `audit-depth` |

---

## Scope & Research Principles

Crymeariver is built around four strict engineering principles:

1. **Reproducible Weaknesses Paired with Controls:**  
   Every `KIND = "attack"` script (`300` multi-seed crypto/vector attack reproductions across `C1`–`C750`) is AST-verified by `audit-depth` to import a crypto library or vector fixture, execute `>= 5` seeded trials, and assert a negative-control arm (e.g., `b=0` HNP control, RSA-OAEP against Hastad $e=3$, verify-before-release against Bellcore CRT faults, Encrypt-then-MAC against CBC padding oracle, unique-nonce controls against AES-GCM/CTR/OFB, CSPRNG controls against MT19937/ECDSA-LCG, Feldman VSS against Shamir malleability, and HMAC against SHA-256 length extension). The remaining `454` `KIND = "model"` scripts cover RFC/ACVP/Wycheproof conformance, C++20 CT-kernel equivalence, milestone gates, and protocol/ZK/MPC/hardware invariant models.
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
├── challenges/                         # 650-challenge suite (C1–C650)
│   ├── _common.py                      # Deterministic seeded_rng, welch_t_statistic, interleaved_timing
│   ├── registry.py                     # Single-source-of-truth auto-discovery & phasing registry
│   ├── run_all.py                      # Parallel master runner (--jobs, --filter, --category, --junit, --sarif)
│   └── c1_c2a_verify.py ... c650_chain_ai_dp_mpc_beacon_manipulation.py
├── crymeariver_cli.py                  # Unified CLI (run, list, profile, verify-ct-asm, audit-repo, check-docs, ...)
├── crypto_kernels.cpp                  # C++20/OpenMP/AVX2 CT kernels, dudect t-tests & Montgomery CIOS
├── kernels_ctypes.py                   # Python ctypes bindings for libcrypto_kernels.so
├── batch_modexp.cu                     # CUDA batched fixed-iteration pow_mod (sm_120)
├── c29_cayley_tensor_qubit.cu          # CUDA 16x16 Cayley tensor-cell state-vector kernel
├── tests/                              # Pytest suite, kernel unit tests & bundled ACVP fixtures
│   ├── test_all.py
│   ├── test_kernels.py
│   └── fixtures/acvp/                  # Bundled FIPS 203/204 ACVP 3-vector sample subset
├── pqc_and_formal/                     # Post-quantum & side-channel verification helpers
├── .github/workflows/                  # CI (ci.yml) + automated tag-triggered GitHub Releases (release.yml)
├── Dockerfile                          # 2-stage slim reproducible container image
├── Makefile                            # Build, test, test-sanitizers (ASan+UBSan), verify-ct-asm, typecheck
├── CHALLENGE_WEAKNESSES.md             # Full 650-challenge catalog, remediations & Lean 4 links
├── CRYPTO_KERNELS.md                   # C++20 & CUDA kernel architecture and benchmarks
├── PCA_REPORT.md                       # Side-channel & suite-wide 650-challenge PCA + benchmark report
├── RESULTS.md / RESULTS.json           # Verbatim generated challenge suite results
├── dashboard.html                      # Interactive dark-mode 650-challenge explorer (via build-dashboard)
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

### 2. Run the 650-Challenge Suite
```bash
# Full parallelized fast sweep (~61s on 8 cores) regenerating RESULTS.md + RESULTS.json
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
python3 crymeariver_cli.py check-docs      # Verify all 650 challenge IDs are documented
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

## Challenge Suite Architecture (`C1`–`C650`)

### Category Breakdown (`challenges/registry.py`)

| Category | Count | Focus Areas |
| :--- | :---: | :--- |
| `general` | **184** | ZK/SNARKs/STARKs, FHE, Blockchain/Web3, TEE/SGX/SEV-SNP, PKI/CT/Sigstore/TUF/SLSA, OAuth/WebAuthn/SAML, Quantum |
| `symmetric_hash` | **153** | AES-GCM/SIV/OCB2/CBC/CTR/ECB/XTS, ChaCha20-Poly1305, Ascon, SipHash, SHA-2/3, Poseidon, Merkle–Damgård, HKDF, Argon2 |
| `rsa_factoring` | **86** | Wiener, Boneh–Durfee, Coppersmith, Hastad, Franklin–Reiter, Bellcore CRT, Bleichenbacher, Manger, Marvin, ROCA, Rabin, Williams $p+1$ |
| `ecc_dlog` | **67** | HNP/Minerva/Polynonce, Smart's anomalous curve, Pohlig–Hellman, Kangaroo, BSGS, invalid-curve/twist, Ed25519/Ed448, BLS, FROST, Schnorr |
| `ct_sidechannel` | **51** | 28 branchless C++20 CT kernels, `dudect` Welch's *t*-tests, Kocher timing, KyberSlash, Lucky13, CRIME/BREACH, ASCAD CPA/PCA, Cache/Spectre |
| `protocols_mpc` | **33** | TLS 1.3/0-RTT, SSH Terrapin, Noise, Signal X3DH/Double Ratchet, MLS TreeKEM, OPAQUE/SPAKE2, Shamir/Feldman VSS, SPDZ, Yao, OT, PSI |
| `pqc_lattice` | **26** | ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205), NTRU, Falcon, BIKE/HQC, McEliece, UOV, SQIsign, LWE/BKZ/Babai CVP |

### Milestone & Era Roadmap

| Range | Milestone / Theme | Representative Highlights |
| :--- | :--- | :--- |
| **`C1`–`C100`** | Foundations, Lattice, Side-Channel & `C100` Gate | `C1`/`C2A`/`C2B` RSA-896/250/QS, `C3` Batch GCD, `C4` Wiener, `C5` P-256 HNP, `C6` Nonce Reuse, `C7` Coppersmith, `C8` Hastad, `C9` Bellcore, `C10` Bleichenbacher, `C11` ASCAD CPA/PCA, `C12` Shor QFT, `C13` FIPS 203/204/205 ACVP, `C24`/`C25`/`C26` LWE/Space/Boneh–Durfee, `C27` Kocher, `C30`/`C31`/`C32`/`C33`/`C34`/`C35` Babai/Fourier/LSB/CBC, `C36`/`C37`/`C38`/`C39`/`C40` Malleability/Broadcast/DH/CTR/OFB, C++20 CT S-box/memcmp/cswap |
| **`C101`–`C200`** | Classical, Symmetric, Protocol & `C200` Gate | Hybrid KEMs, AES-GCM/CBC/CTR/OFB/CFB/XTS, JWT, RFC 3394 Key Wrap, HKDF, Shamir/Feldman VSS, Ed25519, Schnorr, Dixon/Fermat/Pollard factoring |
| **`C201`–`C300`** | Deep Protocol, Parsing & `C250`/`C300` Gates | Multi-prime RSA, RC4 FMS, Merkle odd-leaf (CVE-2012-2459), X.509/ASN.1, TLS/SSH/PKI edge cases, hash-concatenation ambiguity |
| **`C301`–`C400`** | Modern Attacks & `C350`/`C400` Quadricentennial Gate | WOTS+, NTRU NTT invertibility, CT SCT forgery, ZK nullifiers, ElGamal small-subgroup, POLYVAL key reuse, BLS rogue-key, Tompa–Woll, Kyber FO oracle, PLONK Frozen Heart |
| **`C401`–`C466`** | Fringe Protocols & 28-Symbol CT-ASM Kernels | SipHash, FPE, OPAQUE, ECVRF, Noise, MLS TreeKEM, GG18 MtA, CKKS Li–Micciancio, X3DH, Bulletproofs, FROST, Poseidon, OCB2, Invisible Salamanders, KZG, TPM 2.0, UOV, SSH Terrapin, **28 branchless C++20 CT kernels** |
| **`C467`–`C500`** | Hard Cryptanalysis, "Impossible Yet Real" & `C500` Gate | Smart's $p$-adic anomalous curve, Merkle–Hellman, BDF partial key exposure, Pollard Kangaroo, BSGS, Williams $p+1$, Berlekamp–Massey, Psychic Signatures (CVE-2022-21449), Cube-root RSA forge, CRIME/BREACH, DSKS, Nostradamus/Herding, Joux multicollision, Grover, ECB Penguin, PKZIP inversion |
| **`C501`–`C600`** | Extreme Real-World, Web3, Hardware & `C600` Sexcentennial Gate | BGV/TFHE, Circom/Halo2/Nova/Groth16/PLONK/Plookup, ROCA/Lucky13/DROWN/Logjam/FREAK/EFAIL/Minerva/KyberSlash/Marvin, TLS 1.3 0-RTT/QUIC/Sigstore/TUF/SLSA, PKCS#11/SGX/SEV-SNP/EMV/KNOB/Dragonblood/KRACK, Ethereum `ecrecover(0x0)`/EIP-712, SPDZ/Yao/ORAM/Mironov DP/DLG, Shor order finding |
| **`C601`–`C630`** | Frontier Waves (ZK, PQC/Quantum, Crypto Eng, Hardware, MPC/FHE, E2EE/Identity) | `Num2Bits` alias, FRI, STARK AIR, LogUp, Frozen Heart, UOV Kipnis–Shamir, NTRU subfield, RLWE bias, Simon Even–Mansour, QROM, BER/DER, X.509 SAN/CN, EFAIL, Dual_EC_DRBG, PKCS#11 HSM, AES DFA, Ed25519 fault, Hertzbleed DVFS, masked glitch, 2nd-order CPA, BitForge, MuSig2, CKKS IND-CPA$^D$, Chou–Orlandi OT, PSI-CA, MLS TreeKEM, PQXDH X-Wing, WebAuthn, OAuth2 PKCE, OPAQUE |
| **`C631`–`C650`** | Multi-Stage Exploit-Chain Suite (20 Chains Across `C1`–`C630`) | End-to-end 3- and 4-stage chains (SSO takeover, PKI/TLS replay, Silicon→HSM, ZK-bridge drain, Threshold custody, MLS wiretap, RNG→PQC, Mail/Storage, Classic RSA/ECDSA/AEAD/DH/Lattice/Side-channel, Enterprise Auth, Transport/QPACK, Sigstore/TUF, Wireless/EMV, Web3/Groth16, AI/DP/MPC/Beacon) with defense-in-depth stage-patching proofs |

For the complete 650-challenge index with exact weakness descriptions and mitigations, see [CHALLENGE_WEAKNESSES.md](CHALLENGE_WEAKNESSES.md), [PCA_REPORT.md](PCA_REPORT.md), and [RESULTS.md](RESULTS.md).

---

## Milestone & Era Roadmap

| Era / Release | Challenge Band | Representative Highlights | Status |
| :--- | :--- | :--- | :---: |
| **Foundations (`v1.0`–`v3.0`)** | `C1`–`C100` | RSA-896/250, Pollard-Rho, Batch GCD, Wiener, HNP (`fpylll`), ECDSA nonce reuse, Coppersmith, Hastad, Bellcore CRT, Bleichenbacher, ASCAD PCA, Shor, FIPS 203/204/205 ACVP, C++20 CT kernels, Suite PCA (`C77`), `C100` gate | Completed |
| **Protocol & Side-Channel Depth (`v4.0`–`v7.0`)** | `C101`–`C400` | RC4 FMS/bias, CBC-R, SSH Terrapin, Minerva, LadderLeak, AEAD streams, AES-XTS, ECB splicing, GCM-SIV POLYVAL, pairing/BLS/VRF/threshold conformance, `C200`/`C250`/`C300`/`C350`/`C400` gates | Completed |
| **Extreme Real-World & Sexcentennial (`v8.0`–`v10.0`)** | `C401`–`C600` | COSE/Kerberos, Double Ratchet, Smart anomalous curve, Williams $p+1$, Berlekamp–Massey, Herding, DROWN, JWT `kid`, TLS 0-RTT, QUIC/DTLS/QPACK, Sigstore/TUF, EMV/BLE KNOB/WPA3/KRACK, Web3/Groth16/Plookup, SPDZ/Yao/ORAM/Mironov DP/DLG, 28 CT-ASM `0 jcc` kernels, `C500`/`C550`/`C600` gates | Completed |
| **Frontier Waves & Exploit Chains (`v11.0.0`)** | `C601`–`C650` | 30 frontier challenges (Advanced ZK, UOV/NTRU/RLWE/Simon/QROM, BER/DER/X.509/EFAIL/Dual_EC/HSM, AES DFA/Ed25519 fault/Hertzbleed/DOM/2nd-order CPA, BitForge/MuSig2/CKKS/OT/PSI-CA, MLS/PQXDH/WebAuthn/PKCE/OPAQUE), **20 multi-stage exploit chains (`C631`–`C650`)**, pure Lean 4 proofs, interactive GitHub Pages dashboard, 13 `docs/` deep-dive guides | Completed |
| **Septingentennial & PQC/TEE/ZK (`v12.0.0`)** | `C651`–`C700` | 50 challenges (TEEs, McEliece/SIDH, KZG/HyperNova, Cloud KMS, SAML XSW, C2PA, Wycheproof/RFC OpenSSL conformance, `C700` gate), `C3`/`C7` `--fast` support, C++20 PQC Barrett/Montgomery CT kernels, and 5 standalone Lean 4 specs (`make lean-check`, `C13` pilot) | **Current** |
| **Next Horizon (`v13.0.0`)** | `C701`–`C750` | 50 next-gen items (`4` `KIND = "attack"` reproductions passing `audit-depth`: `C701` ML-KEM-768 FO timing vs `ML_KEM_768.decaps`, `C702` FROST RFC 9591 KAT + Schnorr verify + 3-session share recovery, `C741` 16-class ML EM template + Coron blinding chance control, `C742` RSA-2048 RFC 7517 KAT + Bellcore fault; `46` `KIND = "model"` conformance/protocol/ZK/MPC/HW models including FIPS 204 ACVP `C710`, RFC 9449 `C711`, RFC 9052 `C712`, RFC 9180 `C715`, Falcon 72-bit RCDT `C718`, OIDC `C746`; see [NEXT_GEN_ATTACK_PATHS.md](docs/NEXT_GEN_ATTACK_PATHS.md)) | **Current** |

---

## C++20 Constant-Time Kernel Suite (`crypto_kernels.cpp`)

All **28 scalar `c_ct_*` symbols** in `libcrypto_kernels.so` are compiled with `-O3 -march=x86-64-v2 -std=c++20` and verified branchless (`0` conditional jump `jcc` instructions) via `objdump` in `crymeariver_cli.py verify-ct-asm` (and asserted in `C446`):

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
| `challenges/run_all.py` | Full 650-challenge fast sweep (`--jobs 8 --seed 1337`) | `~85 s` (`0 FAIL`) |
| `p384_hnp_challenge.py` | 22x22 Decimal-GSO LLL (32-bit MSB bias) | `~80–95 s per recovery` |
| `rsa896_3k3_challenges.py` | RSA-3072 keygen / shared-prime `gcd` / Wiener | `5–110+ s (random)` / `0.0145 ms` / `0.12 ms` |
| `exponential_bypass_methods.py` | Shor QFT (`N=15`) / Smooth-Relation Sieve (35-bit) | `3.27 ms` / `49.68 ms` |

---

## CI/CD & Release Automation

- **Continuous Integration (`.github/workflows/ci.yml`):** Runs Python 3.10+ dependency checks, `ruff` linting, C++20 kernel builds + ASan/UBSan sanitizers, `verify-ct-asm` (`28` symbols `0 jcc`), `pytest`, `challenges/run_all.py --fast --jobs 8`, `audit-repo`, `check-docs`, and a dedicated `sagemath/sagemath:latest` container job.
- **Automated Releases (`.github/workflows/release.yml`):** Pushing any `v*.*.*` tag automatically builds and publishes a GitHub Release with `RESULTS.md` and `RESULTS.json` attached.

---

## Documentation, Security & Citation

- [CHALLENGE_WEAKNESSES.md](CHALLENGE_WEAKNESSES.md) — Complete 650-challenge catalog, mitigations & Lean 4 cross-references
- [PCA_REPORT.md](PCA_REPORT.md) — Side-channel & suite-wide 650-challenge PCA + benchmark report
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
