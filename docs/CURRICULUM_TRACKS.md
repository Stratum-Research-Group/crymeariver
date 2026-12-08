# Crymeariver Curated Learning Tracks & University Curriculum (`C1`–`C700`)

> Four structured, hands-on tracks built directly from Crymeariver's 700 reproducible challenges. Every command runs locally with deterministic seeded output (`--seed 1337`).

---

## Track 1: Applied Cryptography Engineering 101
- **Topics:** Padding oracles, AEAD nonce reuse, MAC timing, PRNG cloning, RSA/ECDSA implementation pitfalls.
- **Hands-On Lab:**
  ```bash
  python3 challenges/c6_ecdsa_nonce_reuse.py
  python3 challenges/c17_aes_gcm_nonce_reuse.py
  python3 challenges/c18_aes_cbc_padding_oracle.py
  python3 challenges/c21_mt19937_clone.py
  python3 challenges/c22_sha256_length_extension.py
  python3 challenges/c43_hmac_timing_sidechannel.py
  python3 challenges/c641_chain_classic_aead_mac_collapse.py
  ```

## Track 2: Post-Quantum Cryptography (PQC) Migration Lab
- **Topics:** NIST FIPS 203/204/205 ACVP, LWE/BKZ/CVP, UOV, NTRU, McEliece GJS, SIDH Castryck–Decru, Shor & Simon, hybrid X25519MLKEM768.
- **Hands-On Lab:**
  ```bash
  python3 challenges/c13_pqc_acvp_verify.py
  python3 challenges/c24_lwe_bkz.py --fast
  python3 challenges/c606_pqc_uov_kipnis_shamir_oil_subspace_attack.py
  python3 challenges/c607_pqc_ntru_overstretched_subfield_norm_leak.py
  python3 challenges/c609_quantum_simon_even_mansour_period_recovery.py
  python3 challenges/c653_pqc_mceliece_gjs_reaction_decoding_failure.py
  python3 challenges/c694_pqc_hybrid_tls_downgrade_binder.py
  ```

## Track 3: Zero-Knowledge Proofs, MPC & Web3 Auditing Bootcamp
- **Topics:** Under-constrained R1CS `Num2Bits`, FRI, STARK AIR, LogUp, Frozen Heart, KZG toxic waste, HyperNova folding, BitForge, MuSig2, CKKS IND-CPA$^D$, EVM `ecrecover(0x0)`.
- **Hands-On Lab:**
  ```bash
  python3 challenges/c601_zk_r1cs_underconstrained_num2bits_alias.py
  python3 challenges/c602_zk_fri_low_degree_proximity_gap_forgery.py
  python3 challenges/c605_zk_recursive_snark_frozen_heart_fiat_shamir.py
  python3 challenges/c621_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py
  python3 challenges/c623_fhe_ckks_ind_cpad_approximate_key_recovery.py
  python3 challenges/c655_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py
  python3 challenges/c634_chain_zk_rollup_l2_bridge_drain.py
  ```

## Track 4: Hardware, Silicon & Constant-Time Assembly Engineering
- **Topics:** Branchless `0 jcc` / ARM64 CT-ASM, ASan/UBSan fuzzing, AES DFA, Ed25519 faults, Hertzbleed DVFS, DOM glitches, 2nd-order CPA, TVLA Welch's *t*-test, Lean 4 proofs.
- **Hands-On Lab:**
  ```bash
  make all && python3 crymeariver_cli.py verify-ct-asm
  make fuzz-smoke && python3 scripts/trace_lab.py --demo
  python3 challenges/c616_hw_aes_dfa_piret_quisquater_last_round_fault.py
  python3 challenges/c617_hw_ed25519_deterministic_nonce_fault_recovery.py
  python3 challenges/c620_hw_second_order_cpa_masked_aes_sbox.py
  lean pqc_and_formal/ConstantTimePrimitives.lean
  ```
