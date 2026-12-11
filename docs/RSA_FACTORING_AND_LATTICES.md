# RSA, Integer Factorization & Lattice Reduction Deep Dive

> **Scope:** Classical & lattice-based RSA attacks—from shared-prime Batch GCD and Fermat close-primes to Wiener/Boneh–Durfee small-$d$, Coppersmith univariate/bivariate roots, Hastad broadcast, Franklin–Reiter, Bleichenbacher/LSB oracles, and Williams $p+1$—across `crymeariver` (`C1`–`C650`).

---

## 1. Prime-Generation & Factoring Weaknesses
- **Historical GNFS Milestones (`C234`, `C2A`):** Exact verification of published RSA-896 (896-bit) and RSA-250 (829-bit) factorizations with 40-round Miller–Rabin primality proofs.
- **Pollard's Rho Ladder (`C235`) & Williams $p+1$ (`C270`):** Demonstrates sub-millisecond Pollard-Rho on 35–60-bit moduli (with bounded 128-bit negative control) and Lucas-sequence factoring when $p + 1$ is smooth (`C270`).
- **Batch GCD (`C236`) & Fermat Close-Prime Factoring (`C286`):** Product/remainder-tree Batch GCD recovers shared primes across $10\text{k}$ moduli (`0` false positives); Fermat's method factors 2048-bit moduli in seconds when $|p - q| \ll N^{1/4}$.
- **Remediation:** Generate independent $\ge 1536$-bit primes from a post-boot OS CSPRNG (or migrate to ECC / ML-KEM).

---

## 2. Small Private Exponent & Coppersmith Lattice Attacks
- **Wiener's Continued Fractions (`C237`):** Recovers $d < N^{0.25}/3$ in milliseconds (`delta=0.20`: `20/20`, `delta >= 0.28`: `0/20` negative control).
- **Boneh–Durfee (`C332`):** Extends small-$d$ recovery past Wiener's bound up to $d < N^{0.292}$ using SageMath LLL on bivariate modular polynomials (`512-bit`, `delta=0.26`: `3/3` recovered vs. full-$d$ control `0/3`).
- **Coppersmith Partial-$p$ (`C330`) & Stereotyped Messages (`C328`):** Howgrave–Graham / SageMath `small_roots()` factors $N$ given $\ge 55\%$ of $p$'s MSBs (`C330`) and recovers 64-bit unknown suffixes of $e=3$ stereotyped messages (`C328`).
- **Remediation:** Always use $e = 65537$ (ensuring $d \approx N$) and randomized OAEP/PSS padding.

---

## 3. Algebraic, Broadcast & Oracle Attacks Without Factoring
- **Hastad Broadcast (`C327`, `C322`) & Franklin–Reiter (`C319`, `C317`):** Recovers unpadded $e=3$ / $e=5$ plaintexts sent to $e$ recipients via CRT + integer $e$-th root, or related messages $(m, a m + b)$ via polynomial GCD over $\mathbb{Z}_N[x]$.
- **Common Modulus (`C285`) & $e=3$ Signature Forgery (`C287`, `C308`):** Bézout's identity recovers $m$ when two keys share $N$ with $\gcd(e_1, e_2) = 1$; lax PKCS#1 v1.5 verifiers accept forged cube-root signatures.
- **Bleichenbacher PKCS#1 v1.5 (`C310`, `C224`) & LSB Parity Oracle (`C311`):** Adaptive $[2B, 3B - 1]$ interval narrowing and binary-search parity oracles recover full RSA plaintexts without factoring.
- **Remediation:** Mandatory RSA-OAEP (encryption), RSA-PSS (signatures), distinct moduli per keypair, and implicit rejection.

---

## 4. Reproducible Commands

```bash
python3 challenges/c237_wiener_sweep.py
python3 challenges/c327_hastad_broadcast.py
python3 challenges/c285_rsa_common_modulus.py
python3 challenges/c319_franklin_reiter.py
python3 challenges/c270_williams_p_plus_1_lucas_factoring.py
python3 challenges/c846_chain_classic_rsa_key_recovery_forgery.py
```
