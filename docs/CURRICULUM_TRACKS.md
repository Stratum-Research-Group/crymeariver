# Crymeariver Curated Learning Tracks & University Curriculum (`C1`–`C700`)

> Four structured, hands-on tracks built directly from Crymeariver's 700 reproducible challenges. Every command runs locally with deterministic seeded output (`--seed 1337`).

---

## Track 1: Applied Cryptography Engineering 101
- **Topics:** Padding oracles, AEAD nonce reuse, MAC timing, PRNG cloning, RSA/ECDSA implementation pitfalls.
- **Hands-On Lab:**
  ```bash
  python3 challenges/c565_ecdsa_nonce_reuse.py
  python3 challenges/c300_aes_gcm_nonce_reuse.py
  python3 challenges/c46_cbc_padding_oracle.py
  python3 challenges/c91_mt19937_clone.py
  python3 challenges/c157_hash_length_extension.py
  python3 challenges/c1110_hmac_timing.py
  python3 challenges/c1158_chain_classic_aead_mac_collapse.py
  ```

## Track 2: Post-Quantum Cryptography (PQC) Migration Lab
- **Topics:** NIST FIPS 203/204/205 ACVP, LWE/BKZ/CVP, UOV, NTRU, McEliece GJS, SIDH Castryck–Decru, Shor & Simon, hybrid X25519MLKEM768.
- **Hands-On Lab:**
  ```bash
  python3 challenges/c444_pqc_acvp.py
  python3 challenges/c461_lwe_bkz_ladder.py --fast
  python3 challenges/c710_pqc_uov_kipnis_shamir_oil_subspace.py
  python3 challenges/c711_pqc_ntru_overstretched_subfield_norm_leak.py
  python3 challenges/c42_quantum_simon_even_mansour_period_recovery.py
  python3 challenges/c660_pqc_mceliece_gjs_reaction_decoding_failure.py
  python3 challenges/c661_pqc_hybrid_tls_downgrade_binder.py
  ```

## Track 3: Zero-Knowledge Proofs, MPC & Web3 Auditing Bootcamp
- **Topics:** Under-constrained R1CS `Num2Bits`, FRI, STARK AIR, LogUp, Frozen Heart, KZG toxic waste, HyperNova folding, BitForge, MuSig2, CKKS IND-CPA$^D$, EVM `ecrecover(0x0)`.
- **Hands-On Lab:**
  ```bash
  python3 challenges/c841_zk_r1cs_underconstrained_num2bits_alias.py
  python3 challenges/c855_zk_fri_low_degree_proximity_gap_forgery.py
  python3 challenges/c287_zk_recursive_snark_frozen_heart_fiat_shamir.py
  python3 challenges/c547_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py
  python3 challenges/c713_fhe_ckks_ind_cpad_approximate_key_recovery.py
  python3 challenges/c636_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py
  python3 challenges/c1151_chain_zk_rollup_l2_bridge_drain.py
  ```

## Track 4: Hardware, Silicon & Constant-Time Assembly Engineering
- **Topics:** Branchless `0 jcc` / ARM64 CT-ASM, ASan/UBSan fuzzing, AES DFA, Ed25519 faults, Hertzbleed DVFS, DOM glitches, 2nd-order CPA, TVLA Welch's *t*-test, Lean 4 proofs.
- **Hands-On Lab:**
  ```bash
  make all && python3 crymeariver_cli.py verify-ct-asm
  make fuzz-smoke && python3 scripts/trace_lab.py --demo
  python3 challenges/c1129_hw_aes_dfa_piret_quisquater_last_round_fault.py
  python3 challenges/c1130_hw_ed25519_deterministic_nonce_fault_recovery.py
  python3 challenges/c1132_hw_second_order_cpa_masked_aes_sbox.py
  lean pqc_and_formal/ConstantTimePrimitives.lean
  ```
