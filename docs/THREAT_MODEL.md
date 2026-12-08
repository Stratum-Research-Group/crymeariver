# Formal Threat Model & Adversary Taxonomy (`crymeariver` — 700 Challenges)

> **Scope:** Defines the six canonical adversary classes modeled across Crymeariver's 11 cryptographic categories (`C1`–`C700`) and maps each adversary capability to its corresponding verification challenges and mitigations.

---

## 1. Adversary Classes

| Class | Capabilities | Representative Categories | Primary Mitigations Verified |
| :--- | :--- | :--- | :--- |
| **A1 — Passive Network / Ciphertext-Only** | Observes ciphertexts, public keys, handshakes, and metadata (`C1`, `C3`, `C4`, `C17`, `C21`, `C22`, `C396`, `C614`) | `rsa_factoring`, `symmetric_hash`, `ecc_dlog` | CSPRNG keys, unique AEAD nonces, HMAC/SHA-3, RSA-3072 / ECC / PQC |
| **A2 — Active MitM & Oracle Adversary** | Modifies, replays, downgrades, or injects chosen ciphertexts/handshakes (`C10`, `C18`, `C280`, `C532`, `C612`, `C613`, `C626`–`C630`, `C658`) | `protocols_mpc`, `exploit_chains`, `symmetric_hash` | AEAD (Encrypt-then-MAC), TLS 1.3 + strict KEX, RFC 5280 SAN-first, RFC 9420 `GroupContext`, X-Wing IND-CCA2 |
| **A3 — Local Microarchitectural / Timing / DVFS** | Measures execution time, cache lines, branch predictors, or DVFS frequency (`C27`, `C43`, `C59`, `C61`, `C76`, `C253`, `C284`, `C597`, `C598`, `C618`, `C652`, `C660`) | `ct_sidechannel`, `hardware_faults` | 28 branchless `0 jcc`/ARM64 C++20 CT kernels, `dudect` TVLA, dual-rail HW balancing, index masking |
| **A4 — Physical Power / EM & Fault Injection** | Collects power/EM traces or injects voltage/clock/laser glitches (`C9`, `C11`, `C616`, `C617`, `C619`, `C620`, `C693`) | `hardware_faults`, `ct_sidechannel` | Verify-after-sign, redundant compute, 2nd-order (3-share) masking, registered DOM barriers, FIPS 140-3 zeroize |
| **A5 — Malicious Prover / MPC Participant** | Deviates arbitrarily from ZK, threshold, FHE, or OT/PSI protocols (`C568`, `C579`, `C601`–`C605`, `C621`–`C625`, `C655`, `C656`, `C696`, `C697`) | `zk_verifiable`, `protocols_mpc`, `web3_supply_ai` | Strict `< p` R1CS range checks, full Fiat–Shamir transcript absorption, CGGMP21 `fac` ZK proofs, MuSig2 KeyAgg, CKKS noise-flooding |
| **A6 — Quantum Adversary (Q1 / Q2)** | Runs Shor, Grover, Simon, or QROM superposition attacks (`C12`, `C25`, `C29`, `C599`, `C609`, `C610`) | `pqc_lattice` | NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), hybrid X25519MLKEM768, collapsing commitments |

---

## 2. Out-of-Scope Boundaries
- Crymeariver never targets live third-party networks, production keys, or unauthorized accounts.
- All attacks operate strictly on published historical moduli (RSA-896, RSA-250) or locally generated, ephemeral, deterministic seeded keys (`--seed 1337`).
