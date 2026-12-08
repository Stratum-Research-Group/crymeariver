# Security Policy

All scripts, attack reproductions, and constant-time kernels in **Crymeariver** are provided strictly for **educational, defensive engineering, and authorized cryptographic security research**.

---

## 1. Authorized Research Scope & Non-Weaponization

- All `C1`–`C650` demonstrations target **published historical factorizations** (e.g., RSA-896, RSA-250) or **locally generated, ephemeral, deterministic seeded keys, oracles, and fault models**.
- No challenge or helper script targets external hosts, third-party services, or production credentials.
- Every attack script is paired with an explicit **negative control** or hardened reference implementation demonstrating the standard mitigation (RSA-OAEP, Encrypt-then-MAC, AES-GCM-SIV, RFC 6979 / CSPRNG nonces, BIP-62 low-$s$, Feldman VSS, FO implicit rejection, constant-time Montgomery ladders, and FIPS 203/204/205 PQC).

---

## 2. Production Usage Warning

- **Do not** copy non-constant-time demo helpers (e.g., `gen_prime`, toy textbook RSA/ECDSA/ElGamal/Paillier wrappers, or reduced-round ciphers) into production systems.
- Even where C++20 `c_ct_*` kernels are verified branchless (`0 jcc`) via `verify-ct-asm` and tested under `dudect`, **Crymeariver is a research and verification workbench, not a FIPS-validated production cryptographic library**. Use audited libraries (e.g., BoringSSL, OpenSSL 3.x, libsodium, liboqs, RustCrypto) for production deployments.

---

## 3. Repository Hygiene & Secret Scanning

- `python3 crymeariver_cli.py audit-repo` scans all tracked repository files for accidental private-key PEM blocks, API tokens, or hardcoded credentials and is enforced in CI.
- All challenge randomness is seeded deterministically via `challenges/_common.py` (`seeded_rng`) for reproducibility; never use seeded PRNGs for real key generation.

---

## 4. Reporting a Vulnerability

If you discover a security issue in Crymeariver's C++20/CUDA kernels (e.g., memory safety under ASan/UBSan, a compiler-introduced branch in a `c_ct_*` symbol, or a broken negative control):

1. Open a private security advisory via GitHub Security Advisories on [Stratum-Research-Group/crymeariver](https://github.com/Stratum-Research-Group/crymeariver/security/advisories), or
2. Submit a minimal reproducible test case (including `g++ --version`, `objdump` output, or `pytest` command) to the maintainers.
