# Zero-Knowledge Proofs & Verifiable Computation Deep Dive

> **Scope:** Arithmetization bugs, Fiat–Shamir transcript soundness, polynomial commitment proximity gaps, lookup argument wrap-around, and pairing-based proof malleability across `crymeariver` (`C1`–`C650`).

---

## 1. Arithmetization & Constraint-System Failures

### 1.1 Under-Constrained `Num2Bits` Field-Wrap Aliasing (`C596`)
- **Mechanism:** Decomposing a scalar field element $x \in \mathbb{F}_p$ into $n = \lceil \log_2 p \rceil$ bits without constraining $\sum_{i=0}^{n-1} 2^i b_i < p$ allows any $x < 2^n - p$ to be represented by **two** valid bit-vectors: $x$ and $x + p$. In privacy protocols (e.g., Tornado/Semaphore nullifiers), this lets a prover mint two distinct nullifiers for the same secret note.
- **Remediation:** Enforce a canonical `< p` comparator (`Num2Bits_strict` in Circom).

### 1.2 STARK AIR Missing Boundary Constraints (`C597`)
- **Mechanism:** An Algebraic Intermediate Representation (AIR) requires three constraint classes: initial boundary ($a_0 = 1, a_1 = 1$), transition ($a_{i+2} = a_{i+1} + a_i \bmod p$), and final boundary ($a_{N-1} = \text{pub\_out}$). Omitting the final boundary lets a prover submit an honest trace while asserting an arbitrary forged public output.
- **Remediation:** Enforce all boundary polynomials alongside transition constraints.

---

## 2. Fiat–Shamir & Polynomial Commitment Soundness

### 2.1 Recursive SNARK "Frozen Heart" (`C202`)
- **Mechanism:** Deriving the Fiat–Shamir challenge $e = H(R)$ without absorbing the verification key $\text{VK}$ and public inputs $\text{pub\_in}$ allows replaying or forging a valid proof $(R, z)$ for an unrelated statement.
- **Remediation:** Absorb domain separator, verification key, all public inputs, and all prover commitments in canonical order: $e = H(\text{dom} \parallel \text{VK} \parallel \text{pub\_in} \parallel R)$.

### 2.2 FRI Predictable Folding Challenge (`C610`)
- **Mechanism:** In FRI, folding $f(X) = f_{\text{even}}(X^2) + X \cdot f_{\text{odd}}(X^2)$ with challenge $\alpha$ yields $f'(Y) = f_{\text{even}}(Y) + \alpha \cdot f_{\text{odd}}(Y)$. If $\alpha$ is fixed or predictable before commitment, a prover can craft a high-degree polynomial whose high-degree terms satisfy $c_{2k} + \alpha c_{2k+1} \equiv 0 \pmod p$ and collapse to a low-degree polynomial.
- **Remediation:** Derive $\alpha$ via Fiat–Shamir from the Merkle root of the committed evaluations.

---

## 3. Lookup Arguments & Pairing Proof Malleability

### 3.1 LogUp Multiplicity-Overflow Soundness (`C598`)
- **Mechanism:** LogUp checks $\sum_i \frac{1}{\beta + f_i} = \sum_j \frac{m_j}{\beta + t_j} \pmod p$. If witness length reaches the field characteristic $p$, including a bogus element $p$ times contributes $p / (\beta + f_{\text{bogus}}) \equiv 0 \pmod p$ and cancels completely.
- **Remediation:** Enforce `len(witness) < p` and range-check `0 <= m_j <= len(witness)`.

### 3.2 Groth16 $(r, s)$ Rescaling & Plookup Table Commitment (`C566`–`C570`)
- **Mechanism:** Groth16 proofs $(A, B, C)$ can be malleated to $(r A, r^{-1} B, C)$ without knowing the witness (`C545`), breaking naive proof-hash nullifiers; Halo2 IPA without blinding leaks witness (`C593`); Nova folding without cross-term commitment breaks soundness (`C594`); Plookup without fixed table commitment accepts forged tables (`C609`).
- **Remediation:** Bind nullifiers to public inputs rather than raw proof bytes, always blind IPA polynomials, commit to Nova cross-terms $T$, and fix preprocessed lookup tables.

---

## 4. Reproducible Commands

```bash
python3 challenges/c841_zk_r1cs_underconstrained_num2bits_alias.py
python3 challenges/c855_zk_fri_low_degree_proximity_gap_forgery.py
python3 challenges/c842_zk_stark_air_missing_boundary_constraint.py
python3 challenges/c843_zk_logup_multiplicity_overflow_soundness.py
python3 challenges/c287_zk_recursive_snark_frozen_heart_fiat_shamir.py
python3 challenges/c1151_chain_zk_rollup_l2_bridge_drain.py
```
