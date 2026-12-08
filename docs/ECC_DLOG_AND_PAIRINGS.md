# Elliptic Curve Cryptography (ECC), Discrete Logs & Curve Validation Deep Dive

> **Scope:** ECDSA nonce leakage/reuse/HNP, subgroup & twist attacks, anomalous curves, cofactor validation, and signature malleability across `crymeariver` (`C1`–`C650`).

---

## 1. ECDSA Nonce & Lattice Recovery (`C5`, `C6`, `C28`, `C32`, `C253`, `C284`)
- **Exact Nonce Reuse (`C6`):** Two signatures $(r, s_1), (r, s_2)$ sharing $k$ immediately reveal $k = (z_1 - z_2)(s_1 - s_2)^{-1} \bmod n$ and $d = (s_1 k - z_1) r^{-1} \bmod n$ (`1,000/1,000` on P-256 and P-384).
- **Hidden Number Problem (`C5`, `C253`, `C284`):** Partial MSB/LSB nonce leakage (even sub-bit bias in LadderLeak `C253` or variable-length timing in Minerva `C284`) reduces ECDSA key recovery to Kannan-embedding SVP solved via LLL/BKZ-20.
- **Fourier Bias (`C32`) & LCG Nonces (`C28`):** Recovers private key suffixes via Bleichenbacher's Fourier transform or 3-signature LCG algebraic elimination.
- **Remediation:** RFC 6979 deterministic nonces + constant-time fixed-length scalar multiplication + low-$s$ canonicalization (`C36`).

---

## 2. Subgroup, Twist & Curve-Validation Attacks (`C15`, `C16`, `C38`, `C467`, `C496`, `C529`–`C531`)
- **Pohlig–Hellman (`C15`) & Small-Subgroup Confinement (`C38`):** Smooth group orders allow solving DLog modulo each small prime factor and combining via CRT. Fix: safe primes ($p = 2q + 1$) and prime-order subgroup validation.
- **Invalid-Curve ECDH (`C16`) & Quadratic-Twist CRT (`C496`):** Omitting the curve equation check $y^2 \equiv x^3 + ax + b \pmod p$ lets an attacker submit points on weak curves/twists to leak $d \bmod p_i$.
- **Smart's Anomalous Curve Attack (`C467`):** When $\#E(\mathbb{F}_p) = p$, the $p$-adic elliptic logarithm solves ECDLP in linear time $O(\log p)$. Fix: reject any curve with $\#E = p$.
- **Cofactor & Edge-Point Checks (`C529`–`C531`):** X25519 must reject all-zero shared secrets (`C529`); Ed448 Goldilocks must handle cofactor-4 torsion (`C530`); secp256r1 verifiers must reject the point at infinity (`C531`).

---

## 3. Reproducible Commands

```bash
python3 challenges/c6_ecdsa_nonce_reuse.py
python3 challenges/c15_pohlig_hellman.py
python3 challenges/c16_invalid_curve_ecdh.py
python3 challenges/c467_smart_anomalous_curve_padic_dlog.py
python3 challenges/c496_ecdh_twist_security_invalid_curve_leak.py
python3 challenges/c640_chain_classic_ecdsa_nonce_to_wallet.py
```
