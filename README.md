<p align="center">
  <img src="assets/crymeariver_logo.jpg" alt="Crymeariver — Stratum Research Group" width="700" />
</p>

# Crymeariver

**Reproducible Cryptographic Weaknesses, High-Performance Kernels & Hardening Workbench**  
*Developed and maintained by **Stratum Research Group**.*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![C++20](https://img.shields.io/badge/C%2B%2B-20%20%7C%20OpenMP-00599C.svg)](CRYPTO_KERNELS.md)
[![CUDA](https://img.shields.io/badge/CUDA-sm__120-76B900.svg)](https://developer.nvidia.com/cuda-toolkit)
[![Release](https://img.shields.io/github/v/release/Stratum-Research-Group/crymeariver?color=blue)](https://github.com/Stratum-Research-Group/crymeariver/releases)
[![Organization](https://img.shields.io/badge/Owner-Stratum%20Research%20Group-black.svg)](https://github.com/Stratum-Research-Group/crymeariver)

**Crymeariver** (*Cry Me a River*) is an open-source cryptographic research, attack-reproduction, and hardening workbench created by **Nicholas Charles Mynhardt** (**Stratum Research Group**). It pairs reproducible implementations of classical, lattice, side-channel, and protocol-level cryptographic failures with bare-metal C++20/OpenMP and CUDA execution kernels, alongside verified mitigations and post-quantum (FIPS 203/204/205) reference checks.

---

## Scope & Research Principles

Crymeariver is designed around four core engineering principles:

1. **Reproducible Weaknesses, Not Hand-Waving:**  
   Every attack script (`C1`–`C378`) is paired with an asserted negative control or is itself an asserted mitigation/conformance test (alongside CT-kernel correctness, `dudect` Welch's *t*-test / `objdump` branchless checks, benchmarks, and suite integrity gates; e.g., `b=0` HNP control, RSA-OAEP against Hastad $e=3$, verify-before-release against Bellcore CRT faults, Encrypt-then-MAC against CBC padding oracle, unique-nonce control against AES-GCM/CTR/OFB, CSPRNG controls against MT19937/ECDSA-LCG/Xorshift32, Feldman VSS against Shamir malleability, and HMAC against SHA-256 length extension / CBC-MAC).
2. **Strict Target Boundaries:**  
   All targets are published historical factorizations (RSA-896, RSA-250) or locally generated seeded keys, oracles, and fault models. None of the demonstrations break properly generated, full-entropy RSA-3072 or P-384 keys.
3. **Bare-Metal & GPU Acceleration:**  
   Compute-intensive primitives—Montgomery CIOS modular exponentiation (`__uint128_t`), branchless / fixed-iteration & variable-time `pow_mod64`, OpenMP + SIMD bucketed line-sieving, P-384 Jacobian arithmetic, batched fixed-iteration `pow_mod`, and $16\times 16$ Cayley tensor-cell kernels—are implemented in standalone C++20 and CUDA (`sm_120`) with Python `ctypes` bindings.
4. **Defense-in-Depth, PQC & Formal-Proof Provenance:**  
   Attack modules are paired with hardening reference implementations (RFC 6979 deterministic nonces, post-sign CRT verification, RSA-OAEP, low-$s$ canonicalization), byte-for-byte NIST ACVP `keyGen` verification for ML-KEM (FIPS 203) and ML-DSA (FIPS 204) in `C13` (`tests/fixtures/acvp/` holds a 3-vector subset for clean clones), and Lean 4 formal-proof cross-references from [Stratum-Research-Group/0.LeanMathlibs_proofed](https://github.com/Stratum-Research-Group/0.LeanMathlibs_proofed).

---

## Workspace Layout

```text
crymeariver/
├── assets/                          # Project branding & visual assets
│   └── crymeariver_logo.jpg
├── challenges/                      # Proper challenges suite (C1–C246)
│   ├── run_all.py                   # Parallel master runner (--fast, --json, --summary, --strict)
│   └── c1_c2a_verify.py ... c246_sha256_concat_field_confusion.py
├── tests/                           # Pytest suite, kernel unit tests & bundled ACVP fixtures
│   ├── test_all.py
│   ├── test_kernels.py              # Dedicated C++20 branchless/CT kernel unit tests
│   └── fixtures/acvp/               # Bundled FIPS 203/204 ACVP 3-vector sample subset
├── pqc_and_formal/                  # Post-quantum & side-channel verification
│   ├── mlkem_keycheck.py
│   ├── slh_dsa_ref.py
│   └── test_sidechannels.py
├── crypto_kernels.cpp               # C++20 Montgomery CIOS, branchless/vartime pow_mod64, OpenMP/SIMD sieve
├── batch_modexp.cu                  # CUDA batched fixed-iteration pow_mod (RTX 5060 Ti)
├── c29_cayley_tensor_qubit.cu       # CUDA 16x16 Cayley tensor-cell state-vector kernel
├── p384_hnp_challenge.py            # P-384 ECDSA Hidden Number Problem (Decimal-GSO LLL)
├── rsa896_3k3_challenges.py         # RSA-896 & RSA-3072 factoring / Wiener / shared-prime GCD
├── residual_attacks_and_solutions.py# Residual attack vectors & hardening controls
├── pca_analysis.py                  # Synthetic / simulated PCA side-channel demo
├── exponential_bypass_methods.py    # Shor QFT (N=15) & 35-bit smooth-relation sieve
├── RESULTS.md / RESULTS.json        # Generated challenge suite output (Markdown + JSON)
├── CRYPTO_KERNELS.md                # C++20 & CUDA kernel architecture and benchmarks
└── README.md
```

---

## Setup & Build

### Python Environment
Requires **Python 3.10+**, `g++` (C++20 + OpenMP), and optionally CUDA `nvcc` and `sagemath`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# Optional lattice extras (for C5, C24):
# pip install -r requirements-extras.txt
```

### C++20 & CUDA Kernels
```bash
# Build C++20 kernels & shared library (libcrypto_kernels.so)
make all && ./crypto_kernels

# Build CUDA batch ModExp (RTX 5060 Ti / sm_120)
/opt/cuda/bin/nvcc -O3 batch_modexp.cu -o batch_modexp && ./batch_modexp
```

### Run the Challenge Suite
Run all proper challenges (`C1`–`C13`) and regenerate [RESULTS.md](RESULTS.md):
```bash
python3 challenges/run_all.py
```

- **Challenges (`challenges/`):** `run_all.py` executes `C1`, `C2A`, `C2B`, `C4`, `C5`, `C6`, `C7` (if `sage` is installed), `C8`, `C9`, `C12`, and `C13` (if `a/` vectors are present). `C3`, `C10`, and `C11` are standalone scripts.
- **Standalone Demos:**
  - P-384 ECDSA HNP (Biased Nonce): `python3 p384_hnp_challenge.py` ([P384_HNP_WEAKNESS.md](P384_HNP_WEAKNESS.md))
  - RSA-896 & RSA-3072: `python3 rsa896_3k3_challenges.py` ([RSA_896_3K3_WEAKNESS.md](RSA_896_3K3_WEAKNESS.md))
  - Residual Attacks & Hardening: `python3 residual_attacks_and_solutions.py` ([RESIDUAL_ATTACKS_AND_SOLUTIONS.md](RESIDUAL_ATTACKS_AND_SOLUTIONS.md))
  - PCA Side-Channel Demo: `python3 pca_analysis.py`
  - Shor QFT (`N=15`) & 35-bit Sieve: `python3 exponential_bypass_methods.py` ([BYPASSING_EXPONENTIAL_SEARCH.md](BYPASSING_EXPONENTIAL_SEARCH.md))

---

## Observed Benchmarks (Ryzen 5 7600X + RTX 5060 Ti)

| Component | Workload | Measured Time |
| :--- | :--- | :--- |
| `crypto_kernels.cpp` | `bucketed_sieve_omp` (1M elements, 95 primes) | `2.49 ms` |
| `batch_modexp.cu` | `1,048,576 x 64-bit` CT `pow_mod` (RTX 5060 Ti) | `146.95 ms` |
| `nist_seed_bench.cu` | `4,294,967,296` ($2^{32}$) SHA-1 hashes (`sm_120`, `LOP3.B32`, RTX 5060 Ti) | `0.342 s` (`12.55 GH/s`) |
| `nist_seed_bench.cpp` | `20,000,000` SHA-1 hashes (Ryzen 5 7600X OpenMP) | `0.916 s` (`21.84 MH/s`) |
| `p384_hnp_challenge.py` | 22x22 Decimal-GSO LLL (32-bit MSB bias) | `~80–95 s per recovery` |
| `rsa896_3k3_challenges.py` | RSA-3072 keygen / shared-prime `gcd` / Wiener | `5–110+ s (random)` / `0.0145 ms` / `0.12 ms` |
| `exponential_bypass_methods.py` | Shor QFT (`N=15`) / Smooth-Relation Sieve (35-bit) | `3.27 ms` / `49.68 ms` |

---

## Claims vs. Evidence

| Item | Claim | Evidence / Scope |
| :--- | :--- | :--- |
| `C1` (RSA-896), `C2A` (RSA-250) | Published factor verification | Checks `p*q == N` + 40-round Miller-Rabin (not a factoring run) |
| `C2B`, `C3`, `C4`, `C5`, `C6`, `C7`, `C8`, `C9`, `C10`, `C12` | Seeded local challenges | Reproducible local keys/faults/oracles; see [RESULTS.md](RESULTS.md) |
| `C13` (ML-KEM / ML-DSA) | ACVP vector length check | Checks `ek/dk/pk/sk` byte lengths & `tcId` against `a/` |
| `C11` (ASCAD) | Real-trace CPA & PCA-Template | On `data/ASCAD.h5` (50x2,000 subsets): 1st-order CPA (`97/256`) and class-mean PCA-Template (`186.0/256` median) both stay near random on masked traces |

---

## Challenge Index (`C1`–`C246`)

| ID | Script | What It Demonstrates |
| :--- | :--- | :--- |
| `C1` | `c1_c2a_verify.py` | Verifies published RSA-896 factors ($p \cdot q = N$, 40-round Miller-Rabin) |
| `C2A` | `c1_c2a_verify.py` | Verifies published RSA-250 factors |
| `C2B` | `c2b_factoring_ladder.py` | Scaled Pollard-rho factoring ladder (35, 48, 60-bit) |
| `C3` | `c3_batch_gcd.py` | Batch GCD product/remainder tree on shared-prime corpus (`N=1k, 10k`) |
| `C4` | `c4_wiener_sweep.py` | Wiener small-$d$ continued-fraction sweep ($\delta = 0.20$–$0.40$) |
| `C5` | `c5_hnp_fpylll_grid.py` | `fpylll` LLL/BKZ-20 HNP grid on P-256 & P-384 + `b=0` control |
| `C6` | `c6_ecdsa_nonce_reuse.py` | Closed-form ECDSA nonce-reuse recovery (`1000/1000` on P-256 & P-384) |
| `C7` | `c7_coppersmith.sage` | SageMath `small_roots` partial-$p$ factoring (`45%`–`60%`) |
| `C8` | `c8_hastad_broadcast.py` | Hastad $e=3$ CRT broadcast (`200/200`) + RSA-OAEP control |
| `C9` | `c9_crt_fault.py` | Bellcore 2048-bit CRT fault (`1000/1000`) + verify-before-release control |
| `C10` | `c10_bleichenbacher.py` | Bleichenbacher 1998 PKCS#1 v1.5 padding oracle (1024-bit) |
| `C11` | `c11_ascad_pca.py` | Real `ASCAD.h5` 1st-order CPA + 50-subset PCA-Template + shuffled control |
| `C12` | `c12_shor_and_resources.py` | Shor simulator (`N=15, 21, 35`) + state-vector FFT QFT (`N=143`) + RSA-2048 estimate |
| `C13` | `c13_pqc_acvp.py` | Byte-for-byte FIPS 203 ML-KEM & FIPS 204 ML-DSA `keyGen` ACVP (`kyber-py`/`dilithium-py`) |
| `C14` | `c14_common_modulus.py` | RSA common-modulus Extended GCD (`200/200`) + different-modulus control |
| `C15` | `c15_pohlig_hellman.py` | Pohlig-Hellman + BSGS discrete log on smooth-order group (`50/50`) + safe-prime control |
| `C16` | `c16_invalid_curve_ecdh.py` | Invalid-curve ECDH attack (`10/10`) + validating-server control |
| `C17` | `c17_aes_gcm_nonce_reuse.py` | AES-GCM nonce-reuse GHASH key $H$ recovery & tag forgery + unique-nonce control (`0/10`) |
| `C18` | `c18_cbc_padding_oracle.py` | AES-CBC PKCS#7 padding oracle (`10/10`) + Encrypt-then-MAC oracle control (`0/10`) |
| `C19` | `c19_fermat_close_primes.py` | Fermat close-prime 2048-bit RSA factoring (`10/10`) + random-prime control |
| `C20` | `c20_franklin_reiter.py` | Franklin-Reiter $e=3$ related-message polynomial GCD (`50/50`) + unrelated control |
| `C21` | `c21_mt19937_clone.py` | MT19937 state cloning (`100/100`) + `secrets.randbits(32)` CSPRNG control (`0/100`) |
| `C22` | `c22_hash_length_extension.py` | SHA-256 length-extension forgery (`20/20`) + HMAC control (`0/20`) |
| `C23` | `c23_e3_sig_forgery.py` | Bleichenbacher $e=3$ signature forgery (`20/20` lax, `0/20` strict) |
| `C24` | `c24_lwe_bkz_ladder.py` | LWE primal uSVP BKZ-20 ladder + Paper 3 LWE Dual Attack (`50/50` vs `14/50` uniform) |
| `C25` | `c25_sha1_space_probes.py` | Differential, $\mathbb{F}_2$ ANF degree, and CUDA/NumPy Grover ($N=1024$) space probes |
| `C26` | `c26_boneh_durfee.sage` | Boneh-Durfee small-$d$ ($d < N^{0.292}$) via Herrmann-May LLL + resultant ($\delta=0.27$, SageMath) |
| `C27` | `c27_kocher_timing.py` | Kocher differential timing attack on variable-time modexp + constant-time `libcrypto_kernels.so` control |
| `C28` | `c28_ecdsa_lcg_nonces.py` | ECDSA P-256 key recovery from 3 LCG-linked nonces via `fpylll` LLL + CSPRNG control (`0/10`) |
| `C29` | `c29_cayley_tensor_qubit.py` | Cayley-unitary $16\times 16$ tensor-cell qubit sim (OOM guard, E8/Leech, Q8.8 drift, symplectic, 64q Clifford, CUDA/NumPy) |
| `C30` | `c30_babai_cvp.py` | Babai's Nearest Plane CVP + LLL orthogonality defect (`20/20`) + large-noise control (`0/20`) |
| `C31` | `c31_lwe_babai_cvp.py` | LWE-to-CVP reduction via Babai Nearest Plane on $q$-ary lattice $\Lambda_q(A)$ + large-noise control |
| `C32` | `c32_bleichenbacher_fft_ecdsa.py` | Bleichenbacher Fourier bias attack on 2-bit MSB-biased ECDSA P-256 nonces + CSPRNG control |
| `C33` | `c33_coppersmith_stereotyped.sage` | Coppersmith stereotyped-message RSA ($e=3$, 1024-bit): 64-bit suffix recovery (`5/5`) + 512-bit control (`0/5`) |
| `C34` | `c34_rsa_lsb_oracle.py` | RSA 1024-bit LSB/parity oracle binary search (`5/5`) + RSA-OAEP negative control (`0/5`) |
| `C35` | `c35_cbc_bitflip.py` | AES-CBC IV bit-flipping malleability (`20/20`) + AES-GCM authenticated control (`0/20`) |
| `C36` | `c36_ecdsa_malleability.py` | ECDSA P-256 signature malleability ($s \to n - s$, `20/20`) + BIP-62 low-$s$ canonicalization control (`0/20`) |
| `C37` | `c37_hastad_e5.py` | Hastad broadcast attack ($e=5$, 1024-bit RSA, `20/20`) + RSA-OAEP negative control (`0/20`) |
| `C38` | `c38_dh_small_subgroup.py` | Diffie-Hellman small-subgroup confinement (`20/20`) + safe-order check control (`0/20`) |
| `C39` | `c39_aes_ctr_nonce_reuse.py` | AES-CTR nonce-reuse keystream recovery (`50/50`) + unique-nonce control (`0/50`) |
| `C40` | `c40_weak_kdf_vs_pbkdf2.py` | Unsalted SHA-256 PIN crack vs PBKDF2-HMAC-SHA256 (100k iterations) stretch control |
| `C41` | `c41_weak_prng_rsa.py` | Weak-PRNG RSA shared-prime GCD factoring (`10/10`) + `os.urandom` control (`0/10`) |
| `C42` | `c42_aes_ecb_distinguisher.py` | AES-ECB IND-CPA block-repetition distinguisher (`50/50`) + AES-CBC random-IV control (`0/50`) |
| `C43` | `c43_hmac_timing.py` | HMAC early-exit byte-comparison timing leak vs `hmac.compare_digest` constant-time control |
| `C44` | `c44_shamir_feldman_vss.py` | Shamir 3-of-5 secret sharing (`20/20`) + Feldman VSS forged-share rejection (`20/20`) |
| `C45` | `c45_chacha20_poly1305_nonce_reuse.py` | ChaCha20-Poly1305 nonce-reuse $(r, s)$ key recovery & forgery + unique-nonce control (`0/10`) |
| `C46` | `c46_rsa_blinding.py` | RSA 1024-bit multiplicative blinding side-channel mitigation (`50/50` unique internal inputs) |
| `C47` | `c47_schnorr_rogue_key.py` | Schnorr nonce-reuse key recovery (`20/20`) & multi-sig rogue-key forgery + PoP control (`0/20`) |
| `C48` | `c48_x25519_small_order.py` | X25519 cofactor-8 small-order point torsion check (RFC 7748 all-zero rejection `3/3`) |
| `C49` | `c49_merkle_second_preimage.py` | Merkle tree second-preimage / leaf-node confusion (`1/1`) + RFC 6962 `0x00`/`0x01` control (`0/1`) |
| `C50` | `c50_jwt_key_confusion.py` | JWT `alg:none` & RS256-to-HS256 key-confusion forgery + strict allowlist control (`0/2`) |
| `C51` | `c51_dh_mitm_vs_signed_ecdhe.py` | Unauthenticated X25519 DH MitM (`1/1`) + ECDSA-signed ephemeral ECDHE control (`0/1`) |
| `C52` | `c52_hkdf_domain_separation.py` | HKDF-SHA256 omitted-`info` key collision (`1/1`) + domain-separation `info` control (`0/1`) |
| `C53` | `c53_crt_fault_native_guard.py` | Native C++20 `libcrypto_kernels.so` CRT fault guard (`0/100` leaks) + OpenMP 1k batched modexp |
| `C54` | `c54_aes_gcm_non96_iv.py` | AES-GCM non-96-bit IV GHASH $J_0$ derivation + strict 96-bit IV control (`0/3`) |
| `C55` | `c55_textbook_rsa_homomorphism.py` | Textbook RSA multiplicative existential signature forgery (`20/20`) + RSA-PSS control (`0/1`) |
| `C56` | `c56_shamir_biased_coeff.py` | Shamir $t-1$ biased-coefficient leak (`20/20`) + full-field CSPRNG control (`0/20`) |
| `C57` | `c57_rsa_pss_vs_pkcs1v15.py` | RSA-PSS randomized salt (`20/20` unique) vs PKCS#1 v1.5 deterministic signatures (`1/20`) |
| `C58` | `c58_chacha20_nonce_reuse.py` | ChaCha20 stream-cipher nonce-reuse keystream recovery (`50/50`) + unique-nonce control (`0/50`) |
| `C59` | `c59_ct_sbox_lookup.py` | Constant-time C++20 `c_sbox_ct_lookup` (`256/256` exact, `idx0_vs_idx255_ratio ~ 1.0x`) |
| `C60` | `c60_ed25519_context_sep.py` | Ed25519 RFC 8032 deterministic signing + cross-context domain-separation control (`0/1`) |
| `C61` | `c61_ct_memcmp.py` | Constant-time C++20 `c_memcmp_ct` kernel verification (`byte0_vs_byte63_ratio ~ 1.0x`) |
| `C62` | `c62_manger_oracle.py` | RSA-OAEP Manger's `>= B` 1-bit oracle attack (512-bit, `5/5`) + uniform-error control (`0/5`) |
| `C63` | `c63_x25519_clamping.py` | X25519 RFC 7748 scalar clamping (`200/200` cofactor-8 & 255-bit) vs unclamped violations |
| `C64` | `c64_hybrid_x25519_mlkem.py` | Post-quantum hybrid KEM (X25519 + ML-KEM-768 via HKDF-SHA256, `10/10`) + single-component leak control (`0/10`) |
| `C65` | `c65_ct_select_u64.py` | Constant-time C++20 `c_select_u64_ct` conditional-select kernel (`10,000/10,000` exact) |
| `C66` | `c66_siv_nonce_misuse_resistant.py` | Nonce-misuse-resistant Synthetic-IV (SIV, `0/20` leaks) vs raw AES-CTR nonce reuse (`20/20` leaks) |
| `C67` | `c67_hybrid_ed25519_mldsa.py` | Post-quantum hybrid signature (Ed25519 + ML-DSA-65, `10/10` verified, `0/10` tamper bypass) |
| `C68` | `c68_wiener_vs_bd_boundary.py` | RSA small-$d$ boundary summary: Wiener (`0.20`=`10/10`, `0.27`=`0/10`) vs Boneh-Durfee (`C26`=`3/3`) |
| `C69` | `c69_pollard_rho_dlog.py` | Pollard's Rho discrete-log attack ($O(\sqrt{q})$) + 256-bit bounded-step control (`0/3`) |
| `C70` | `c70_birthday_collision.py` | Birthday collision attack on 32-bit truncated SHA-256 + full 256-bit control (`0`) |
| `C71` | `c71_cbcmac_forgery.py` | CBC-MAC variable-length forgery (`20/20`) + HMAC-SHA256 control (`0/20`) |
| `C72` | `c72_rsa_leaked_dp.py` | RSA-CRT 1024-bit factoring from leaked $d_p$ only (`10/10`) + random-$d_p$ control (`0/10`) |
| `C73` | `c73_pollard_p_minus_1.py` | Pollard's $p - 1$ smooth-prime 512-bit RSA factoring (`5/5`) + random-prime control (`0/5`) |
| `C74` | `c74_williams_p_plus_1.py` | Williams' $p + 1$ Lucas-sequence 512-bit RSA factoring (`3/3`) + random-prime control (`0/3`) |
| `C75` | `c75_lenstra_ecm.py` | Lenstra ECM small-factor extraction (20-bit factor in 120-bit $N$) + prime-modulus control (`0/5`) |
| `C76` | `c76_ct_cswap_u64.py` | Constant-time C++20 `c_ct_cswap_u64` conditional-swap kernel (`10,000/10,000` exact) |
| `C77` | `c77_suite_pca_telemetry.py` | Suite-wide SVD/PCA telemetry across `RESULTS.json` (`C1`–`C76`) + column-shuffled control |
| `C78` | `c78_hastad_linear_scale.py` | Hastad broadcast with known linear scaling ($m_i = a_i m$, $e=3$, `20/20`) + RSA-OAEP control (`0/20`) |
| `C79` | `c79_aes_gcm_multiblock_aad.py` | AES-GCM 3-block (48B) + non-empty AAD GHASH tag forgery + unique-nonce control (`0/10`) |
| `C80` | `c80_ct_add_sub_mod64.py` | Constant-time C++20 `c_add_mod64_ct` & `c_sub_mod64_ct` kernels (`10,000/10,000` exact) |
| `C81` | `c81_ct_mul_inv_mod64.py` | Constant-time C++20 `c_mul_mod64_ct` & `c_inv_mod64_ct` (Fermat inversion, `5,000/5,000` exact) |
| `C82` | `c82_rsa_cross_mode_confusion.py` | RSA PKCS#1 v1.5 cross-mode padding confusion (`0x00 0x02` vs `0x00 0x01`) + key-separation control (`0/1`) |
| `C83` | `c83_elgamal_malleability_reuse.py` | ElGamal ciphertext malleability (`20/20`) & signature nonce-reuse recovery + unique-nonce control (`0/20`) |
| `C84` | `c84_sha3_sponge_immunity.py` | SHA3-256 Keccak sponge length-extension immunity (`0/20` forged) vs SHA-256 (`C22`) |
| `C85` | `c85_paillier_malleability.py` | Paillier additive homomorphic malleability ($E(m_1+m_2)$, `20/20`) + HMAC control (`0/20`) |
| `C86` | `c86_crt_fault_vs_native.py` | Unguarded RSA-CRT fault factoring (`100/100`) vs native C++20 `c_rsa_crt_decrypt_verified` (`0/100` leaks) |
| `C87` | `c87_scrypt_vs_sha256.py` | Salted memory-hard `scrypt` (`5/5` unique) vs unsalted SHA-256 rainbow-table precomputation (`1/20`) |
| `C88` | `c88_ct_eq_lt_u64.py` | Constant-time C++20 `c_ct_eq_u64` & `c_ct_lt_u64` kernels (`10,000` random + 36 edge pairs exact) |
| `C89` | `c89_ct_zero_nonzero.py` | Constant-time C++20 `c_ct_zero_u64` & `c_ct_nonzero_u64` predicates (`10,000` + 6 edges exact) |
| `C90` | `c90_rsa_e3_low_msg.py` | RSA $e=3$ single-ciphertext low-message cube-root (`20/20`) + RSA-OAEP control (`0/20`) |
| `C91` | `c91_forward_secrecy_ecdhe.py` | Static-static DH forward-secrecy failure (`10/10` exposed) vs ephemeral ECDHE (`0/10`) |
| `C92` | `c92_chacha20_aad_tag_integrity.py` | ChaCha20-Poly1305 AAD & tag integrity verification (`0/50` bypasses) |
| `C93` | `c93_ed25519_batch_verify.py` | Ed25519 batch verification + single-corrupted-signature detection (`20/20` caught) |
| `C94` | `c94_hkdf_entropy_extract.py` | HKDF-SHA256 entropy extraction from biased IKM (`100/100` unique PRKs, uniform byte mean) |
| `C95` | `c95_ct_memzero.py` | Volatile C++20 `c_ct_memzero` secure memory zeroization (`256/256` sizes wiped) |
| `C96` | `c96_aes_gcm_tag_truncation.py` | AES-GCM 8-bit tag truncation blind forgery (`1/1`) vs full 128-bit tag control (`0/256`) |
| `C97` | `c97_sig_size_speed_bench.py` | Signature size & verification benchmark: RSA-1024 PSS (`128B`) vs P-256 (`~71B`) vs Ed25519 (`64B`) |
| `C98` | `c98_dh_generator_validation.py` | DH malicious peer `pub=1` / `pub=p-1` shared-secret collapse vs strict validation (`4/4` rejected) |
| `C99` | `c99_lamport_ots_reuse.py` | Hash-based Lamport OTS 2-message key-reuse leak (~50% private key exposed) vs OTS control |
| `C100` | `c100_milestone_integrity.py` | Suite-wide integrity gate verifying `C1`–`C100` scripts, docstrings, and `RESULTS.json` health |
| `C101` | `c101_wots_checksum_forgery.py` | Winternitz OTS checksum omission chain-forwarding forgery (`20/20`) vs checksum control (`0/20`) |
| `C102` | `c102_hpke_context_binding.py` | HPKE (X25519 + HKDF-SHA256 + AES-256-GCM) context binding (`10/10` unbound vs `0/10` bound replay) |
| `C103` | `c103_ct_memcpy_if.py` | Constant-time C++20 `c_ct_memcpy_if` conditional buffer copy (`1000/1000` exact, `ratio ~ 1.0x`) |
| `C104` | `c104_hmac_short_key_bruteforce.py` | Weak 16-bit HMAC-SHA256 key exhaustive search (`1/1`) vs 256-bit key control (`0/256`) |
| `C105` | `c105_pbkdf2_salt_reuse.py` | PBKDF2-HMAC-SHA256 fixed-salt collision (`1/20` unique) vs per-user 128-bit random salt (`20/20`) |
| `C106` | `c106_merkle_inclusion_proof.py` | RFC 6962 domain-separated 16-leaf Merkle inclusion proofs (`16/16` valid, `0/16` bypasses) |
| `C107` | `c107_aead_key_commitment.py` | AEAD key commitment (`SHA-256("kc-v1" \|\| key \|\| nonce)`, `20/20` valid, `0/20` cross-key bypass) |
| `C108` | `c108_ct_cswap_bytes.py` | Constant-time C++20 `c_ct_cswap_bytes` conditional byte-buffer swap (`1000/1000` exact, `ratio ~ 1.0x`) |
| `C109` | `c109_ecdsa_rfc6979_determinism.py` | RFC 6979 deterministic ECDSA nonce derivation (`20/20` repeat match, `20/20` distinct-msg unique) |
| `C110` | `c110_shamir_share_refresh.py` | Proactive Secret Sharing (Shamir 3-of-5 zero-constant share refresh, `20/20` ok, `0/20` mixed leak) |
| `C111` | `c111_rsa_pss_salt_length.py` | RSA-PSS salt length (`salt_length=0` deterministic `1/20` vs `PSS.MAX_LENGTH` `20/20` unique) |
| `C112` | `c112_hkdf_expand_limit.py` | RFC 5869 HKDF-SHA256 output ceiling (`8,160` bytes OK, `8,161` bytes rejected with `ValueError`) |
| `C113` | `c113_aes_gcm_zero_iv_leak.py` | AES-GCM fixed/zero-IV deterministic ciphertext equality leak (`1/20` unique) vs random nonce (`20/20`) |
| `C114` | `c114_ct_minmax_u64.py` | Constant-time C++20 `c_ct_min_u64` & `c_ct_max_u64` kernels (`10,000` random + `36` edges exact) |
| `C115` | `c115_ed25519_canonical_s_check.py` | Ed25519 RFC 8032 canonical `S < L` malleability rejection (`20/20` valid, `0/20` `S + L` accepted) |
| `C116` | `c116_rsa_oaep_label_binding.py` | RSA-OAEP `label` context binding (`20/20` valid with `ctx-A`, `0/40` wrong-label bypass) |
| `C117` | `c117_hmac_truncation_forgery.py` | 8-bit truncated HMAC-SHA512 blind forgery (`1/1`) vs full 512-bit HMAC-SHA512 (`0/256`) |
| `C118` | `c118_p256_offcurve_point_rejection.py` | NIST P-256 ECDH off-curve public key point rejection (`20/20` valid, `20/20` off-curve rejected) |
| `C119` | `c119_aes_gmac_aad_only.py` | AES-GMAC (AAD-only authentication with empty plaintext, `20/20` valid, `0/20` AAD tamper bypass) |
| `C120` | `c120_ct_rotate_u64.py` | Constant-time UB-free C++20 `c_ct_rotl64` & `c_ct_rotr64` kernels (`10,000` random + `40` edges exact) |
| `C121` | `c121_x448_key_agreement.py` | RFC 7748 X448 (Curve448, 56B) ECDH key agreement (`20/20` matched, `0/20` wrong-peer match) |
| `C122` | `c122_ed448_sign_verify.py` | RFC 8032 Ed448 (114B) sign/verify + 1-bit message/signature tamper rejection (`20/20` valid, `0/20` bypass) |
| `C123` | `c123_aes_key_wrap_rfc3394.py` | RFC 3394 AES-256 Key Wrap (`20/20` exact 40B wrap/unwrap, `0/20` tamper bypass) |
| `C124` | `c124_poly1305_mac_standalone.py` | Standalone Poly1305 one-time MAC (`20/20` valid 16B tags, `0/20` message/tag tamper bypass) |
| `C125` | `c125_aes_key_wrap_with_padding.py` | RFC 5649 AES Key Wrap with Padding (`20/20` non-aligned lengths `1..20B`, `0/20` tamper bypass) |
| `C126` | `c126_ct_bswap_popcount64.py` | Constant-time SWAR C++20 `c_ct_bswap64` & `c_ct_popcount64` kernels (`10,000` random + `7` edges exact) |
| `C127` | `c127_blake2b_keyed_mac.py` | BLAKE2b keyed MAC + `person` domain separation (`20/20` valid, `0/20` cross-person, `0/20` tamper bypass) |
| `C128` | `c128_shake256_xof_domain_sep.py` | SHAKE256 XOF prefix-collision (`20/20` raw) vs domain-separated XOF (`0/20` collisions) |
| `C129` | `c129_aes_ccm_aead.py` | RFC 3610 AES-256-CCM authenticated encryption (`20/20` valid, `0/20` AAD/ciphertext tamper bypass) |
| `C130` | `c130_hkdf_expand_equivalence.py` | RFC 5869 `HKDFExpand` vs full `HKDF` equivalence (`20/20` exact match, `0/20` diff-salt collision) |
| `C131` | `c131_aes_gcmsiv_nonce_misuse.py` | RFC 8452 AES-256-GCM-SIV nonce-misuse resistance (`20/20` distinct CTs, `0/20` tamper bypass) |
| `C132` | `c132_scrypt_cost_scaling.py` | RFC 7914 `scrypt` cost scaling (`n=2^12` vs `n=2^14`, `>1.5x` latency scaling, deterministic) |
| `C133` | `c133_ct_clz_ctz64.py` | Constant-time UB-free SWAR C++20 `c_ct_clz64` & `c_ct_ctz64` (`10,000` random + `66` edges exact) |
| `C134` | `c134_ecdsa_secp256k1_low_s.py` | `secp256k1` ECDSA sign/verify + BIP-62 low-`s` canonicalization (`20/20` valid, `0/20` tamper bypass) |
| `C135` | `c135_sha512_256_distinct_iv.py` | FIPS 180-4 `SHA-512/256` distinct IVs vs naive truncated `SHA-512` (`20/20` distinct) |
| `C136` | `c136_x509_ed25519_cert_verify.py` | X.509 v3 Ed25519 self-signed certificate verification + TBS tamper rejection (`10/10` valid, `0/10` bypass) |
| `C137` | `c137_aes_ocb3_aead.py` | RFC 7253 AES-256-OCB3 authenticated encryption (`20/20` valid, `0/20` AAD/ciphertext tamper bypass) |
| `C138` | `c138_x509_ca_chain_verify.py` | 2-level X.509 v3 Root CA → Leaf Ed25519 chain verification (`10/10` valid, `0/10` rogue CA accepted) |
| `C139` | `c139_ct_absdiff_satsub_u64.py` | Constant-time C++20 `c_ct_abs_diff_u64` & `c_ct_sat_sub_u64` kernels (`10,000` random + `36` edges exact) |
| `C140` | `c140_hkdf_sha512_ceiling.py` | RFC 5869 HKDF-SHA512 vs SHA-256 & `16,320B` ceiling (`20/20` distinct, `16,321B` rejected) |
| `C141` | `c141_rsa_oaep_ind_cpa.py` | RSA-2048 OAEP IND-CPA randomization (`20/20` unique ciphertexts, `0/20` tamper bypass) |
| `C142` | `c142_hmac_sha3_256_integrity.py` | HMAC-SHA3-256 message authentication (`20/20` valid 32B tags, `0/20` message/tag tamper bypass) |
| `C143` | `c143_aes_ecb_byte_at_a_time.py` | AES-ECB byte-at-a-time chosen-plaintext oracle attack (`10/10` recovered) vs AES-CBC control (`0/10`) |
| `C144` | `c144_aes_cbc_iv_equals_key.py` | AES-CBC `IV = Key` key-recovery attack (`20/20` recovered) vs random-IV control (`0/20`) |
| `C145` | `c145_ecdsa_related_nonce_offset.py` | ECDSA P-256 related-nonce (`k2 = k1 + delta`) key recovery (`20/20`) vs CSPRNG control (`0/20`) |
| `C146` | `c146_rsa_blind_sig_forgery.py` | Textbook RSA unconstrained blind-signature forgery (`20/20` forged) vs RSA-PSS control (`0/20`) |
| `C147` | `c147_rc4_second_byte_bias.py` | RC4 Mantin-Shamir second-byte zero bias attack (`5/5` recovered) vs ChaCha20 control (`0/5`) |
| `C148` | `c148_truncated_lcg_crack.py` | Truncated 48-bit LCG (`java.util.Random`-style) state recovery (`10/10` cracked) vs CSPRNG control (`0/10`) |
| `C149` | `c149_aes_ecb_cut_and_paste.py` | AES-ECB cut-and-paste block-splicing privilege escalation (`20/20` forged) vs AES-GCM control (`0/20`) |
| `C150` | `c150_aes_ctr_bitflip_privilege.py` | AES-CTR unauthenticated bit-flipping privilege escalation (`20/20` forged) vs AES-GCM control (`0/20`) |
| `C151` | `c151_repeating_key_xor_crack.py` | Repeating-key XOR / Vigenère cryptanalysis (`10/10` keys recovered) vs ChaCha20 control (`0/10`) |
| `C152` | `c152_rsa_leaked_d_factoring.py` | RSA factoring from leaked `(N, e, d)` via square-root of unity (`20/20` factored) vs wrong-`d` control (`0/20`) |
| `C153` | `c153_xorshift32_state_inversion.py` | Xorshift32 bijective state inversion (`20/20` cracked) vs CSPRNG control (`0/20`) |
| `C154` | `c154_rabin_cca_factoring.py` | Rabin (`e = 2`) chosen-ciphertext factoring attack (`20/20` factored) vs padded-oracle control (`0/20`) |
| `C155` | `c155_aes_ecb_random_prefix_oracle.py` | AES-ECB byte-at-a-time with unknown random prefix (`10/10` recovered) vs AES-CBC control (`0/10`) |
| `C156` | `c156_ctr_many_time_pad_crack.py` | AES-CTR fixed-nonce many-time-pad frequency attack (`10/10` recovered) vs unique-nonce control (`0/10`) |
| `C157` | `c157_srp_zero_key_bypass.py` | SRP-6a zero-client-key (`A = 0 mod N`) login bypass (`20/20` bypassed) vs RFC 5054 control (`0/20`) |
| `C158` | `c158_ecdsa_small_k_bruteforce.py` | ECDSA P-256 16-bit nonce (`k < 65536`) single-signature key recovery (`10/10`) vs CSPRNG control (`0/10`) |
| `C159` | `c159_cbc_mac_iv_forgery.py` | CBC-MAC attacker-controlled IV forgery (`20/20` forged) vs HMAC-SHA256 control (`0/20`) |
| `C160` | `c160_joux_multicollision.py` | Joux's Merkle-Damgård `2^k` multicollision attack (`10/10` 16-way) vs SHA-256 control (`0/10`) |
| `C161` | `c161_knapsack_lll_break.py` | Merkle-Hellman knapsack break via `fpylll` LLL (`10/10` recovered) vs high-density control (`0/10`) |
| `C162` | `c162_rsa_leaked_phi_factoring.py` | RSA-2048 closed-form factoring from leaked $\phi(N)$ (`20/20` factored) vs wrong-$\phi$ control (`0/20`) |
| `C163` | `c163_hill_cipher_kpa_break.py` | Hill cipher ($4 \times 4$ mod 251) known-plaintext matrix inversion (`20/20` recovered) vs AES-128 control (`0/20`) |
| `C164` | `c164_mitm_double_aes.py` | Meet-in-the-middle attack on double-AES (`2x12-bit`, `10/10` recovered) vs 128-bit AES control (`0/10`) |
| `C165` | `c165_lfsr_berlekamp_massey.py` | LFSR stream cipher break via Berlekamp-Massey (`20/20` cracked) vs ChaCha20 control (`0/20`) |
| `C166` | `c166_bsgs_dlog_32bit.py` | Baby-Step Giant-Step ($O(\sqrt{q})$) discrete-log attack (`10/10` recovered) vs large-exponent control (`0/10`) |
| `C167` | `c167_crc32_linearity_forgery.py` | CRC32 linearity / 4-byte GF(2) patch forgery (`20/20` forged) vs SHA-256 control (`0/20`) |
| `C168` | `c168_ecdsa_cross_user_nonce_reuse.py` | ECDSA cross-user nonce reuse attack (`20/20` Bob keys recovered) vs per-user CSPRNG control (`0/20`) |
| `C169` | `c169_affine_cipher_kpa_break.py` | Affine cipher ($C = aP + b \bmod 256$) known-plaintext break (`20/20` recovered) vs AES-128 control (`0/20`) |
| `C170` | `c170_aes_cfb_bitflip_forgery.py` | AES-128-CFB unauthenticated bit-flipping forgery (`20/20` forged) vs AES-GCM control (`0/20`) |
| `C171` | `c171_aes_ofb_iv_reuse.py` | AES-128-OFB IV-reuse keystream recovery (`20/20` recovered) vs unique-IV control (`0/20`) |
| `C172` | `c172_dixon_random_squares.py` | Dixon's random squares factoring attack (`10/10` 28-bit factored) vs prime-modulus control (`0/10`) |
| `C173` | `c173_shamir_additive_malleability.py` | Unauthenticated Shamir secret sharing additive malleability (`20/20` shifted) vs Feldman VSS control (`0/20`) |
| `C174` | `c174_elgamal_small_order_gen.py` | ElGamal small-order generator ($q = 256$) key recovery (`20/20` recovered) vs full-order control (`0/20`) |
| `C175` | `c175_feistel_2round_kpa_break.py` | 2-round Feistel cipher chosen-plaintext key recovery (`20/20` recovered) vs AES-128 control (`0/20`) |
| `C176` | `c176_rsa_common_prime_multi_target.py` | Multi-target RSA shared-prime GCD corpus attack (`10/10` factored) vs independent-prime control (`0/15`) |
| `C177` | `c177_aes_cbc_chosen_iv_distinguisher.py` | AES-CBC predictable-IV IND-CPA distinguisher (BEAST-style, `20/20`) vs random-IV control (`0/20`) |
| `C178` | `c178_caesar_chi_squared_break.py` | Caesar / byte-shift cipher automated chi-squared break (`20/20` recovered) vs ChaCha20 control (`0/20`) |
| `C179` | `c179_ecdsa_zero_sig_bypass.py` | ECDSA `r=0, s=0` psychic-signature verification bypass (`20/20` forged) vs strict range check (`0/20`) |
| `C180` | `c180_rsa_degenerate_e1.py` | RSA degenerate exponent `e = 1` trivial forgery (`20/20` forged) vs RSA-PSS control (`0/20`) |
| `C181` | `c181_otp_crib_drag_recovery.py` | Two-time-pad (OTP key reuse) automated crib-dragging recovery (`20/20`) vs true OTP control (`0/20`) |
| `C182` | `c182_pollard_pm1_factoring.py` | Pollard's $p-1$ factoring on $B$-smooth RSA primes (`10/10`) vs safe-prime control (`0/10`) |
| `C183` | `c183_pollard_rho_dlog.py` | Pollard's Rho discrete logarithm (Floyd cycle detection, `10/10`) vs 64-bit subgroup control (`0/10`) |
| `C184` | `c184_rsa_small_m_cuberoot.py` | RSA $e=3$ unpadded small-message cube-root recovery (`20/20`) vs RSA-OAEP control (`0/20`) |
| `C185` | `c185_dh_unauthenticated_mitm.py` | Unauthenticated X25519 Diffie-Hellman active MITM (`20/20`) vs Ed25519-authenticated DH control (`0/20`) |
| `C186` | `c186_cbcmac_length_extension.py` | CBC-MAC variable-length message-extension forgery (`20/20`) vs HMAC-SHA256 control (`0/20`) |
| `C187` | `c187_vigenere_ic_break.py` | Vigenère Index-of-Coincidence & chi-squared automated break (`20/20`) vs ChaCha20 control (`0/20`) |
| `C188` | `c188_rsa_crt_dp_dq_mismatch.py` | RSA-CRT `dp`/`dq` fault-injection key recovery (`20/20` factored) vs post-sign verify control (`0/20`) |
| `C189` | `c189_ecb_block_reordering.py` | AES-ECB ciphertext block-reordering forgery (`20/20` forged) vs AES-GCM control (`0/20`) |
| `C190` | `c190_dsa_nonce_reuse_recovery.py` | Classic DSA ($\mathbb{Z}_p^*$) nonce-reuse private key recovery (`20/20`) vs distinct-nonce control (`0/20`) |
| `C191` | `c191_hmac_equivalent_keys.py` | HMAC-SHA256 equivalent-key collisions ($|K|>64\text{ B}$ & zero-pad, `20/20`) vs fixed-32B key control (`0/20`) |
| `C192` | `c192_columnar_transposition_break.py` | Columnar transposition cipher automated crib-assisted break (`20/20`) vs ChaCha20 control (`0/20`) |
| `C193` | `c193_rsa_small_crt_dp.py` | RSA small CRT exponent $d_p$ factoring (`10/10`) vs full-size $d_p$ control (`0/10`) |
| `C194` | `c194_cbc_tail_truncation_forgery.py` | AES-CBC unauthenticated tail-truncation forgery (`20/20`) vs AES-GCM control (`0/20`) |
| `C195` | `c195_ecdsa_partial_nonce_search.py` | ECDSA P-256 single-signature partial-nonce suffix search (`10/10`) vs CSPRNG control (`0/10`) |
| `C196` | `c196_paillier_reused_r_leak.py` | Paillier reused-randomness $r$ plaintext-difference leak (`20/20`) vs fresh-$r$ control (`0/20`) |
| `C197` | `c197_rail_fence_cipher_break.py` | Rail-Fence transposition cipher automated crib break (`20/20`) vs ChaCha20 control (`0/20`) |
| `C198` | `c198_xtea_reduced_round_diff.py` | Reduced-round XTEA differential distinguisher (`20/20`) vs full 64-round XTEA control (`0/20`) |
| `C199` | `c199_schnorr_nonce_reuse_recovery.py` | Schnorr signature nonce-reuse private key recovery (`20/20`) vs distinct-nonce control (`0/20`) |
| `C200` | `c200_bicentennial_milestone_gate.py` | Bicentennial milestone integrity & coverage gate (`200+` files, version sync `5.1.0`, `0 FAIL`) |
| `C201` | `c201_aes_gcm_siv_vs_gcm_nonce_reuse.py` | AES-GCM nonce-reuse keystream recovery (`20/20`) vs AES-GCM-SIV resistance (`0/20`) |
| `C202` | `c202_rsa_pkcs1v15_bleichenbacher_06_cube.py` | Bleichenbacher '06 RSA $e=3$ signature forgery (`20/20`) vs strict DER verifier (`0/20`) |
| `C203` | `c203_ecdsa_sighash_single_bug.py` | Bitcoin `SIGHASH_SINGLE` constant-hash replay forgery (`20/20`) vs bound sighash (`0/20`) |
| `C204` | `c204_md_chosen_prefix_collision.py` | Toy 24-bit Merkle-Damgård chosen-prefix collision (`10/10`) vs SHA-256 control (`0/10`) |
| `C205` | `c205_substitution_cipher_bigram_break.py` | Monoalphabetic substitution frequency-order break (`5/5`) vs ChaCha20 control (`0/5`) |
| `C206` | `c206_rsa_small_e_coppersmith_pad.py` | RSA $e=3$ known-prefix short-suffix recovery (`20/20`) vs RSA-OAEP control (`0/20`) |
| `C207` | `c207_chacha20_poly1305_poly_key_reuse.py` | Poly1305 one-time key reuse MAC forgery (`20/20`) vs unique-key control (`0/20`) |
| `C208` | `c208_jwt_alg_none_bypass.py` | JWT `alg: none` signature-stripping bypass (`20/20`) vs strict allowlist verifier (`0/20`) |
| `C209` | `c209_ecdh_twist_security_leak.py` | Quadratic-twist ECDH small-subgroup key-bit leak (`10/10`) vs on-curve validation (`0/10`) |
| `C210` | `c210_des_weak_key_involution.py` | Feistel/DES weak-key involution ($E_K(E_K(P))=P$, `20/20`) vs AES-128 control (`0/20`) |
| `C211` | `c211_pbkdf2_hmac_key_wrap_equiv.py` | PBKDF2-HMAC-SHA256 long-password equivalence collision (`20/20`) vs distinct-password (`0/20`) |
| `C212` | `c212_rsa_malleable_unpadded_multiply.py` | Unpadded RSA CCA multiplicative blinding (`20/20`) vs RSA-OAEP control (`0/20`) |
| `C213` | `c213_aes_gcm_short_nonce_collision.py` | AES-GCM 20-bit nonce birthday collision (`10/10`) vs 96-bit nonce control (`0/10`) |
| `C214` | `c214_ecdsa_pubkey_recovery_ambiguity.py` | ECDSA secp256k1 pubkey recovery ambiguity without `v` (`20/20`) vs bound `v` (`0/20`) |
| `C215` | `c215_elgamal_ciphertext_malleability.py` | ElGamal multiplicative ciphertext malleability (`20/20`) vs AES-GCM control (`0/20`) |
| `C216` | `c216_sha256_xor_mac_forgery.py` | Naive XOR-of-block-hashes MAC forgery (`20/20`) vs HMAC-SHA256 control (`0/20`) |
| `C217` | `c217_rc4_weak_iv_fms_bias.py` | RC4 FMS weak-IV key-byte recovery (`5/5`) vs ChaCha20 control (`0/5`) |
| `C218` | `c218_playfair_digraph_symmetry_break.py` | Playfair reverse-digraph symmetry distinguisher (`20/20`) vs AES-128 control (`0/20`) |
| `C219` | `c219_rsa_multi_prime_shared_factor.py` | Multi-prime RSA ($N=pqr$) shared-factor GCD recovery (`10/10`) vs independent-prime (`0/10`) |
| `C220` | `c220_aes_cbc_iv_first_block_forge.py` | AES-CBC first-block arbitrary forgery via IV manipulation (`20/20`) vs AES-GCM (`0/20`) |
| `C221` | `c221_ed25519_small_order_pubkey_bypass.py` | Ed25519 cofactor identity-pubkey verification bypass (`20/20`) vs strict verifier (`0/20`) |
| `C222` | `c222_dh_composite_modulus_crt.py` | Diffie-Hellman composite-modulus CRT dlog reduction (`10/10`) vs safe-prime (`0/10`) |
| `C223` | `c223_hmac_prefix_oracle_forgery.py` | Byte-by-byte HMAC forgery via early-exit prefix oracle (`20/20`) vs `compare_digest` (`0/20`) |
| `C224` | `c224_feistel_slide_attack_distinguisher.py` | Identical-round-key Feistel slide-attack distinguisher (`20/20`) vs distinct-RK (`0/20`) |
| `C225` | `c225_aes_ctr_counter_wrap_reuse.py` | AES-CTR 8-bit counter wraparound keystream reuse (`10/10`) vs 128-bit CTR (`0/10`) |
| `C226` | `c226_rsa_fermat_imbalanced_shift.py` | Generalized Fermat factoring on $p \approx 3q$ (`10/10`) vs random-ratio control (`0/10`) |
| `C227` | `c227_aes_gcm_zero_ghash_key_forgery.py` | AES-GCM zero GHASH subkey ($H=0$) tag forgery (`20/20`) vs standard AES-GCM (`0/20`) |
| `C228` | `c228_ecdsa_hash_truncation_confusion.py` | ECDSA raw-message truncation confusion forgery (`20/20`) vs SHA-256 ECDSA (`0/20`) |
| `C229` | `c229_shamir_threshold_boundary.py` | Shamir $(3, 5)$ threshold boundary (`20/20` at $t=3$) vs `0/20` at $t-1=2$ |
| `C230` | `c230_speck_reduced_round_diff.py` | Reduced-round Speck32/64 differential distinguisher (`20/20`) vs full 22-round (`0/20`) |
| `C231` | `c231_crc16_linearity_patch.py` | CRC-16/CCITT GF(2) linearity payload patching (`20/20`) vs SHA-256 control (`0/20`) |
| `C232` | `c232_atbash_involution_break.py` | Atbash fixed-involution cipher recovery (`20/20`) vs ChaCha20 control (`0/20`) |
| `C233` | `c233_rsa_reused_prime_different_e.py` | RSA shared-prime cross-key private-exponent recovery (`20/20`) vs independent-prime (`0/20`) |
| `C234` | `c234_aes_cbc_iv_reuse_prefix_leak.py` | AES-CBC static-IV common-prefix distinguisher (`20/20`) vs random-IV control (`0/20`) |
| `C235` | `c235_ecdsa_cross_domain_k_reuse.py` | ECDSA cross-domain deterministic-nonce reuse (`20/20`) vs domain-separated (`0/20`) |
| `C236` | `c236_hkdf_salt_zero_vs_empty.py` | HKDF-SHA256 `salt=None` vs all-zero salt equivalence (`20/20`) vs random-salt (`0/20`) |
| `C237` | `c237_tea_equivalent_keys_property.py` | TEA equivalent-key collision (`20/20`) vs AES-128 control (`0/20`) |
| `C238` | `c238_rot13_self_inverse_break.py` | ROT13 self-inverse substitution recovery (`20/20`) vs ChaCha20 control (`0/20`) |
| `C239` | `c239_merkle_tree_odd_leaf_duplication.py` | Bitcoin Merkle tree odd-leaf duplication (CVE-2012-2459, `20/20`) vs safe tree (`0/20`) |
| `C240` | `c240_rsa_wiener_small_d_512.py` | RSA Wiener continued-fraction recovery on 512-bit small-$d$ (`20/20`) vs $e=65537$ (`0/20`) |
| `C241` | `c241_aes_ecb_known_block_dictionary.py` | AES-ECB known-block dictionary attack on status tokens (`20/20`) vs AES-GCM (`0/20`) |
| `C242` | `c242_ecdsa_low_r_grinding_distinguisher.py` | ECDSA low-$r$ signature grinding bias distinguisher (`20/20`) vs uniform-nonce (`0/20`) |
| `C243` | `c243_chacha20_counter_overlap_reuse.py` | ChaCha20 overlapping block-counter keystream reuse (`20/20`) vs distinct-nonce (`0/20`) |
| `C244` | `c244_pbkdf2_iter1_pin_crack.py` | PBKDF2-HMAC-SHA256 `iter=1` low-entropy PIN crack (`20/20`) vs 128-bit secret (`0/20`) |
| `C245` | `c245_polybius_square_break.py` | Polybius square coordinate substitution recovery (`20/20`) vs ChaCha20 (`0/20`) |
| `C246` | `c246_sha256_concat_field_confusion.py` | SHA-256 flat-concatenation multi-field hash ambiguity (`20/20`) vs length-prefixed (`0/20`) |

### Category Index (`C1`–`C246`)
- **RSA & Factoring:** `C1`, `C2A`, `C2B`, `C3`, `C4`, `C7`, `C8`, `C9`, `C10`, `C14`, `C19`, `C20`, `C23`, `C26`, `C33`, `C34`, `C37`, `C41`, `C46`, `C53`, `C55`, `C57`, `C62`, `C68`, `C72`, `C73`, `C74`, `C75`, `C78`, `C82`, `C85`, `C86`, `C90`, `C97`, `C111`, `C116`, `C141`, `C146`, `C152`, `C154`, `C162`, `C172`, `C176`, `C180`, `C182`, `C184`, `C188`, `C193`, `C196`, `C202`, `C206`, `C212`, `C219`, `C226`, `C233`, `C240`
- **ECC, ECDSA, DH, ElGamal, Schnorr & Ed25519/Ed448:** `C5`, `C6`, `C15`, `C16`, `C28`, `C32`, `C36`, `C38`, `C47`, `C48`, `C51`, `C60`, `C63`, `C69`, `C83`, `C91`, `C93`, `C97`, `C98`, `C102`, `C109`, `C115`, `C118`, `C121`, `C122`, `C134`, `C136`, `C138`, `C145`, `C157`, `C158`, `C166`, `C168`, `C174`, `C179`, `C183`, `C185`, `C190`, `C195`, `C199`, `C203`, `C209`, `C214`, `C215`, `C221`, `C222`, `C228`, `C235`, `C242`
- **Lattice & Post-Quantum (FIPS 203/204/205, Hash-Based & Hybrid):** `C13`, `C24`, `C30`, `C31`, `C64`, `C67`, `C99`, `C101`, `C161`
- **Symmetric, AEAD, Hash & KDF:** `C17`, `C18`, `C21`, `C22`, `C25`, `C35`, `C39`, `C40`, `C42`, `C43`, `C45`, `C49`, `C52`, `C54`, `C58`, `C66`, `C70`, `C71`, `C79`, `C84`, `C87`, `C92`, `C94`, `C96`, `C102`, `C104`, `C105`, `C106`, `C107`, `C112`, `C113`, `C117`, `C119`, `C123`, `C124`, `C125`, `C127`, `C128`, `C129`, `C130`, `C131`, `C132`, `C135`, `C137`, `C140`, `C142`, `C143`, `C144`, `C147`, `C148`, `C149`, `C150`, `C151`, `C153`, `C155`, `C156`, `C159`, `C160`, `C163`, `C164`, `C165`, `C167`, `C169`, `C170`, `C171`, `C175`, `C177`, `C178`, `C181`, `C186`, `C187`, `C189`, `C191`, `C192`, `C194`, `C197`, `C198`, `C201`, `C204`, `C205`, `C207`, `C208`, `C210`, `C211`, `C213`, `C216`, `C217`, `C218`, `C220`, `C223`, `C224`, `C225`, `C227`, `C230`, `C231`, `C232`, `C234`, `C236`, `C237`, `C238`, `C239`, `C241`, `C243`, `C244`, `C245`, `C246`
- **Quantum, Side-Channel, Constant-Time, PCA & Protocol/Threshold:** `C11`, `C12`, `C27`, `C29`, `C44`, `C50`, `C56`, `C59`, `C61`, `C65`, `C76`, `C77`, `C80`, `C81`, `C88`, `C89`, `C95`, `C100`, `C103`, `C108`, `C110`, `C114`, `C120`, `C126`, `C133`, `C139`, `C173`, `C200`, `C229`

---

## Quick Start & CI

```bash
# Build C++20 kernels & run unit tests
make clean && make test

# Run the parallelized fast challenge suite & regenerate RESULTS.md + RESULTS.json
python3 challenges/run_all.py --fast --json

# Run SageMath lattice challenges (requires SageMath)
sage challenges/c7_coppersmith.sage
sage challenges/c26_boneh_durfee.sage
```

GitHub Actions (`.github/workflows/ci.yml`) runs Python 3.10 dependency checks (`pip check`), `ruff` linting, C++20 kernel builds, `pytest`, `challenges/run_all.py --fast`, and a dedicated `sagemath/sagemath:latest` container job.

---

## Documentation & Metadata
- [CRYPTO_KERNELS.md](CRYPTO_KERNELS.md) — C++20 & CUDA kernel architecture and benchmarks
- [PCA_REPORT.md](PCA_REPORT.md) — Synthetic PCA & real `ASCAD.h5` side-channel evaluation report
- [CHALLENGE_WEAKNESSES.md](CHALLENGE_WEAKNESSES.md) — Weaknesses, remediations, and Lean 4 formal-proof cross-references (`0.LeanMathlibs_proofed`)
- [RESULTS.md](RESULTS.md) / [RESULTS.json](RESULTS.json) — Generated challenge suite results
