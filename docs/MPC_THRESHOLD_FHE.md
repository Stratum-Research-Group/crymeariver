# MPC, Threshold Signatures & Fully Homomorphic Encryption (FHE) Deep Dive

> **Scope:** Threshold ECDSA/Schnorr attacks (BitForge, rogue-key MuSig2/FROST), approximate FHE key recovery (CKKS IND-CPA$^D$), TFHE/SPDZ/Yao/ORAM/OT/PSI-CA weaknesses across `crymeariver` (`C1`–`C650`).

---

## 1. Threshold Signatures & Multi-Signatures

### 1.1 BitForge (CVE-2023-33241) Small-Factor Paillier Attack (`C397`)
- **Mechanism:** In GG18/GG20 threshold ECDSA, omitting the ZK no-small-factors proof (`fac`) on a party's Paillier modulus $N = \prod p_i$ leaks the victim's secret ECDSA share $x \bmod p_i$ via MtA/signature verification. Combining residues across small primes via CRT recovers the exact private share $x$.
- **Remediation:** Enforce CGGMP21 ZK Paillier–Blum and no-small-factors (`fac`) proofs.

### 1.2 Naive Schnorr Multi-Sig Rogue-Key Attack vs. MuSig2 KeyAgg (`C652`)
- **Mechanism:** Under naive key aggregation $X_{\text{agg}} = X_1 \cdot X_2$, an attacker registers $X_2 = g^d \cdot X_1^{-1}$, cancelling the victim's key so $X_{\text{agg}} = g^d$ and forging group signatures unilaterally.
- **Remediation:** MuSig2 / FROST KeyAgg weighting $X_{\text{agg}} = \prod X_i^{a_i}$ with $a_i = H(L \parallel X_i)$.

---

## 2. Fully Homomorphic Encryption (FHE)

### 2.1 CKKS IND-CPA$^D$ Approximate Key Recovery — Li–Micciancio (`C517`)
- **Mechanism:** Because CKKS decryption returns $m' = m + e$ (retaining encryption noise $e$), submitting a zero-encryption $(a, b)$ with $b = a s + e \bmod q$ to a decryption oracle leaks $e$ directly, giving a linear equation $a s \equiv b - e \pmod q$ that recovers secret key $s$ in a single query.
- **Remediation:** Add statistical noise-flooding (smudging noise $\gg e$) prior to releasing decrypted CKKS plaintexts.

### 2.2 TFHE Bootstrapping Rounding Margin (`C512`)
- **Mechanism:** Excessive accumulated noise before programmable bootstrapping crosses the test-polynomial rounding boundary, causing decryption/LUT errors.
- **Remediation:** Enforce strict noise-budget tracking and parameter margins.

---

## 3. Oblivious Transfer, PSI-CA, SPDZ & Garbled Circuits
- **Chou–Orlandi Simplest OT (`C653`):** Accepting identity/order-2 point $B = 1$ or $B = p - 1$ collapses OT key entropy ($B^a = 1$). Fix: enforce $1 < B < p$ and $B^q \equiv 1 \pmod p$ + transcript KDF.
- **PSI-CA Duplicate-Element Probe (`C614`):** Undeduplicated receiver multisets (`[target] * 50`) amplify intersection size by 50×, turning cardinality-only PSI into a membership oracle. Fix: deduplicate receiver inputs / OPRF set-uniqueness.
- **SPDZ Active Cheating (`C642`) & Yao Free-XOR (`C612`):** Missing global MAC check allows additive share tampering; Free-XOR offset $\Delta$ with $\text{LSB} = 0$ breaks point-and-permute color-bit privacy.

---

## 4. Reproducible Commands

```bash
python3 challenges/c397_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py
python3 challenges/c652_mpc_frost_musig2_rogue_key_aggregation_attack.py
python3 challenges/c517_fhe_ckks_ind_cpad_approximate_key_recovery.py
python3 challenges/c653_mpc_ot_chou_orlandi_malleability_check.py
python3 challenges/c614_mpc_psi_ca_malicious_receiver_size_probe.py
python3 challenges/c842_chain_threshold_custody_wallet_drain.py
```
