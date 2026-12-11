# Post-Quantum Cryptography (PQC) & Quantum Cryptanalysis Deep Dive

> **Scope:** NIST FIPS 203/204/205 conformance, lattice/LWE/NTRU/UOV cryptanalysis, isogeny/code-based weaknesses, and quantum algorithms (Shor, Grover, Simon, QROM) across `crymeariver` (`C1`–`C650`).

---

## 1. NIST PQC Standards & Conformance (`C314`, `C331`, `C320`, `C321`)
- **ML-KEM (FIPS 203) & ML-DSA (FIPS 204):** Byte-for-byte ACVP `keyGen` verification against bundled NIST test vectors (`tests/fixtures/acvp/`) in `C314`, plus branchless C++20 `c_ct_barrett_reduce_q3329`, `c_ct_kyber_ntt_butterfly`, and `c_ct_reduce_q8380417` (`0 jcc`) and Lean 4 canonical range proof (`pqc_and_formal/ConstantTimePrimitives.lean`).
- **SLH-DSA (FIPS 205):** Full `SHA2-128f` keyGen + sign + verify + tampered-signature rejection in `C314`.
- **Lattice Reduction Baselines:** Primal uSVP BKZ-20 (`C331`), LWE dual distinguisher (`C331`), and Babai CVP (`C320`, `C321`) with large-noise negative controls.

---

## 2. Algebraic & Parameter-Selection Pitfalls (`C606`–`C608`)

### 2.1 Balanced Oil-and-Vinegar Kipnis–Shamir Attack (`C514`)
- **Mechanism:** In balanced OV ($v = o$), central quadratic forms $F_i$ have a zero $o \times o$ oil-oil block, so $M = F_1^{-1} F_2$ maps the secret oil subspace $\mathcal{O}$ into itself. In public coordinates $P_i = S^T F_i S$, $P_1^{-1} P_2$ preserves $S^{-1}(\mathcal{O})$, allowing direct eigenvector recovery.
- **Remediation:** Use unbalanced UOV with $v \ge 2o$.

### 2.2 Overstretched NTRU Subfield Norm-Projection (`C515`)
- **Mechanism:** When NTRU modulus $q \gg N^2$, projecting $h = g f^{-1} \bmod q$ into a proper subfield via relative norm $N_{K/L}(h) = N(g) N(f)^{-1} \bmod q$ preserves smallness enough for subfield lattice reduction to recover $f$.
- **Remediation:** Keep NTRU modulus tight ($q \sim O(N)$, e.g., $q = 2048$ for $N = 509$).

### 2.3 Ring-LWE / Module-LWE Biased Error Distribution (`C516`)
- **Mechanism:** Sampling LWE noise from a non-zero-mean distribution causes linear statistical drift in residuals, yielding a trivial distinguisher from uniform.
- **Remediation:** Sample noise from zero-mean Centered Binomial Distribution ($\text{CBD}_\eta$).

---

## 3. Quantum Cryptanalysis (`C486`, `C79`, `C513`, `C32`, `C463`)
- **Shor's Algorithm (`C486`, `C513`):** Period-finding QFT state-vector simulation (`N=143`, `Q=1024` → `11 x 13`) + exact modular order finding (`N=77, a=2, r=30` → `{7, 11}`) + Gidney–Ekerå RSA-2048 resource estimate (~20M noisy qubits, ~8 hours).
- **Grover's Search (`C79`, `C487`):** Quadratic speedup ($O(\sqrt{N})$) verified in `C79` (`N=1024`, 25 iterations, $p = 0.999$) and `C487` (12-qubit Cayley tensor-cell state-vector).
- **Simon's Algorithm on Even–Mansour (`C32`):** Recovers 16-bit secret keys $(k_1, k_2)$ of 1-round Even–Mansour $E(x) = P(x \oplus k_1) \oplus k_2$ in $O(n)$ (`15`) quantum period-finding queries via $\mathbb{F}_2$ nullspace solving.
- **QROM Collapsing Commitments (`C463`):** Demonstrates why non-injective/truncated commitments break Fiat–Shamir soundness in the Quantum Random Oracle Model vs. full-width collapsing SHA-256 commitments.

---

## 4. Reproducible Commands

```bash
python3 challenges/c314_pqc_acvp_verify.py
python3 challenges/c514_pqc_uov_kipnis_shamir_oil_subspace.py
python3 challenges/c515_pqc_ntru_overstretched_subfield_norm_leak.py
python3 challenges/c516_pqc_rlwe_non_spherical_error_bias_distinguisher.py
python3 challenges/c32_quantum_simon_even_mansour_period_recovery.py
python3 challenges/c463_pqc_qrom_fiat_shamir_rewinding_trapdoor.py
```
