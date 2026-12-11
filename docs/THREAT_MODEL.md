# Formal Threat Model & Adversary Taxonomy (`crymeariver` — 700 Challenges)

> **Scope:** Defines the six canonical adversary classes modeled across Crymeariver's 11 cryptographic categories (`C1`–`C700`) and maps each adversary capability to its corresponding verification challenges and mitigations.

---

## 1. Adversary Classes

| Class | Capabilities | Representative Categories | Primary Mitigations Verified |
| :--- | :--- | :--- | :--- |
| **A1 — Passive Network / Ciphertext-Only** | Observes ciphertexts, public keys, handshakes, and metadata (`C234`, `C236`, `C237`, `C215`, `C55`, `C105`, `C194`, `C63`) | `rsa_factoring`, `symmetric_hash`, `ecc_dlog` | CSPRNG keys, unique AEAD nonces, HMAC/SHA-3, RSA-3072 / ECC / PQC |
| **A2 — Active MitM & Oracle Adversary** | Modifies, replays, downgrades, or injects chosen ciphertexts/handshakes (`C310`, `C36`, `C682`, `C702`, `C1011`, `C33`, `C626`–`C630`, `C1015`) | `protocols_mpc`, `exploit_chains`, `symmetric_hash` | AEAD (Encrypt-then-MAC), TLS 1.3 + strict KEX, RFC 5280 SAN-first, RFC 9420 `GroupContext`, X-Wing IND-CCA2 |
| **A3 — Local Microarchitectural / Timing / DVFS** | Measures execution time, cache lines, branch predictors, or DVFS frequency (`C806`, `C807`, `C757`, `C808`, `C759`, `C772`, `C774`, `C798`, `C1010`, `C799`, `C813`, `C736`) | `ct_sidechannel`, `hardware_faults` | 28 branchless `0 jcc`/ARM64 C++20 CT kernels, `dudect` TVLA, dual-rail HW balancing, index masking |
| **A4 — Physical Power / EM & Fault Injection** | Collects power/EM traces or injects voltage/clock/laser glitches (`C816`, `C811`, `C823`, `C824`, `C825`, `C826`, `C814`) | `hardware_faults`, `ct_sidechannel` | Verify-after-sign, redundant compute, 2nd-order (3-share) masking, registered DOM barriers, FIPS 140-3 zeroize |
| **A5 — Malicious Prover / MPC Participant** | Deviates arbitrarily from ZK, threshold, FHE, or OT/PSI protocols (`C545`, `C642`, `C601`–`C605`, `C621`–`C625`, `C454`, `C599`, `C547`, `C615`) | `zk_verifiable`, `protocols_mpc`, `web3_supply_ai` | Strict `< p` R1CS range checks, full Fiat–Shamir transcript absorption, CGGMP21 `fac` ZK proofs, MuSig2 KeyAgg, CKKS noise-flooding |
| **A6 — Quantum Adversary (Q1 / Q2)** | Runs Shor, Grover, Simon, or QROM superposition attacks (`C486`, `C79`, `C487`, `C513`, `C32`, `C463`) | `pqc_lattice` | NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), hybrid X25519MLKEM768, collapsing commitments |

---

## 2. Out-of-Scope Boundaries
- Crymeariver never targets live third-party networks, production keys, or unauthorized accounts.
- All attacks operate strictly on published historical moduli (RSA-896, RSA-250) or locally generated, ephemeral, deterministic seeded keys (`--seed 1337`).
