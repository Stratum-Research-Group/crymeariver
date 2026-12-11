# Elliptic Curve Cryptography (ECC), Discrete Logs & Curve Validation Deep Dive

> **Scope:** ECDSA nonce leakage/reuse/HNP, subgroup & twist attacks, anomalous curves, cofactor validation, and signature malleability across `crymeariver` (`C1`–`C650`).

---

## 1. ECDSA Nonce & Lattice Recovery (`C329`, `C415`, `C418`, `C439`, `C772`, `C774`)
- **Exact Nonce Reuse (`C415`):** Two signatures $(r, s_1), (r, s_2)$ sharing $k$ immediately reveal $k = (z_1 - z_2)(s_1 - s_2)^{-1} \bmod n$ and $d = (s_1 k - z_1) r^{-1} \bmod n$ (`1,000/1,000` on P-256 and P-384).
- **Hidden Number Problem (`C329`, `C772`, `C774`):** Partial MSB/LSB nonce leakage (even sub-bit bias in LadderLeak `C772` or variable-length timing in Minerva `C774`) reduces ECDSA key recovery to Kannan-embedding SVP solved via LLL/BKZ-20.
- **Fourier Bias (`C439`) & LCG Nonces (`C418`):** Recovers private key suffixes via Bleichenbacher's Fourier transform or 3-signature LCG algebraic elimination.
- **Remediation:** RFC 6979 deterministic nonces + constant-time fixed-length scalar multiplication + low-$s$ canonicalization (`C346`).

---

## 2. Subgroup, Twist & Curve-Validation Attacks (`C416`, `C417`, `C419`, `C385`, `C391`, `C529`–`C531`)
- **Pohlig–Hellman (`C416`) & Small-Subgroup Confinement (`C419`):** Smooth group orders allow solving DLog modulo each small prime factor and combining via CRT. Fix: safe primes ($p = 2q + 1$) and prime-order subgroup validation.
- **Invalid-Curve ECDH (`C417`) & Quadratic-Twist CRT (`C391`):** Omitting the curve equation check $y^2 \equiv x^3 + ax + b \pmod p$ lets an attacker submit points on weak curves/twists to leak $d \bmod p_i$.
- **Smart's Anomalous Curve Attack (`C385`):** When $\#E(\mathbb{F}_p) = p$, the $p$-adic elliptic logarithm solves ECDLP in linear time $O(\log p)$. Fix: reject any curve with $\#E = p$.
- **Cofactor & Edge-Point Checks (`C529`–`C531`):** X25519 must reject all-zero shared secrets (`C394`); Ed448 Goldilocks must handle cofactor-4 torsion (`C336`); secp256r1 verifiers must reject the point at infinity (`C337`).

---

## 3. Reproducible Commands

```bash
python3 challenges/c565_ecdsa_nonce_reuse.py
python3 challenges/c566_pohlig_hellman.py
python3 challenges/c567_invalid_curve_ecdh.py
python3 challenges/c535_smart_anomalous_curve_padic_dlog.py
python3 challenges/c541_ecdh_twist_security_invalid_curve_leak.py
python3 challenges/c1157_chain_classic_ecdsa_nonce_to_wallet.py
```
