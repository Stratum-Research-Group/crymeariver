# Chapter 1 · `LAT` — Lattices, LWE, RLWE, NTRU, KEMs, PQC signatures, FHE

**Volume III** · chapter 1 of 4 · block `LAT` · `C657`–`C759` · 103 items

Domain as the registry defines it: Lattices, LWE, RLWE, NTRU, KEMs, PQC signatures, FHE.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/PQC_AND_QUANTUM.md](../../../../docs/PQC_AND_QUANTUM.md) · [docs/RSA_FACTORING_AND_LATTICES.md](../../../../docs/RSA_FACTORING_AND_LATTICES.md)

Tiers present: easy 29 · medium 49 · hard 15 · advanced 8 · extra 2

Tiers absent: none

Kind: attack 103 · model 0

## easy (29)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C657` | FHE BGV/BFV Noise-Flooding Overflow / Wrap-Around Key Recovery | attack | [c657_fhe_bgv_noise_flooding_overflow_wrap.py](../../../../challenges/c657_fhe_bgv_noise_flooding_overflow_wrap.py) |
| `C658` | Falcon ffSampling Floating-Point Drift Key-Recovery Bias | attack | [c658_falcon_ffsampling_floating_point_drift.py](../../../../challenges/c658_falcon_ffsampling_floating_point_drift.py) |
| `C659` | PQC QROM Fiat-Shamir Rewinding / Missing-Binding Forgery | attack | [c659_pqc_qrom_fiat_shamir_rewinding_trapdoor.py](../../../../challenges/c659_pqc_qrom_fiat_shamir_rewinding_trapdoor.py) |
| `C660` | Classic McEliece / QC-MDPC GJS Reaction Decoding-Failure Attack | attack | [c660_pqc_mceliece_gjs_reaction_decoding_failure.py](../../../../challenges/c660_pqc_mceliece_gjs_reaction_decoding_failure.py) |
| `C661` | PQC Hybrid TLS 1.3 Downgrade Binder Attack | attack | [c661_pqc_hybrid_tls_downgrade_binder.py](../../../../challenges/c661_pqc_hybrid_tls_downgrade_binder.py) |
| `C662` | FHE BGV Modulus-Switching Noise-Scale Congruence Attack | attack | [c662_fhe_bgv_modulus_switching_noise_scale.py](../../../../challenges/c662_fhe_bgv_modulus_switching_noise_scale.py) |
| `C663` | Hybrid PQC TLS Combiner Domain-Separation Downgrade | attack | [c663_hybrid_pqc_tls_downgrade.py](../../../../challenges/c663_hybrid_pqc_tls_downgrade.py) |
| `C664` | FHE Insufficient Noise-Flooding Key Recovery | attack | [c664_fhe_noise_flooding.py](../../../../challenges/c664_fhe_noise_flooding.py) |
| `C665` | HQC Decryption-Failure Oracle Reaction Attack | attack | [c665_hqc_decryption_failure_oracle.py](../../../../challenges/c665_hqc_decryption_failure_oracle.py) |
| `C666` | ML-KEM Ephemeral Eta-Noise / Randomness Reuse Attack | attack | [c666_mlkem_eta_noise_reuse.py](../../../../challenges/c666_mlkem_eta_noise_reuse.py) |
| `C667` | BIKE QC-MDPC Decoding-Failure Reaction Attack | attack | [c667_bike_qc_mdpc_decoding_failure.py](../../../../challenges/c667_bike_qc_mdpc_decoding_failure.py) |
| `C668` | NTRU Prime Missing FO Re-Encryption Round-Trip Check | attack | [c668_ntru_prime_round_trip_check.py](../../../../challenges/c668_ntru_prime_round_trip_check.py) |
| `C669` | CKKS Rescaling / Approximate-FHE Decryption Key-Recovery Leak | attack | [c669_ckks_rescaling_precision_leak.py](../../../../challenges/c669_ckks_rescaling_precision_leak.py) |
| `C670` | TFHE Programmable Bootstrapping (PBS) LUT Negacyclic Overflow | attack | [c670_tfhe_pbs_lut_overflow.py](../../../../challenges/c670_tfhe_pbs_lut_overflow.py) |
| `C671` | MAYO Oil-Subspace Rank / Whipping-Parameter Guard | attack | [c671_mayo_oil_subspace_guard.py](../../../../challenges/c671_mayo_oil_subspace_guard.py) |
| `C672` | HAWK Lattice Signature Gram-Norm Bound Guard | attack | [c672_hawk_gram_norm_guard.py](../../../../challenges/c672_hawk_gram_norm_guard.py) |
| `C673` | FN-DSA (Falcon) NTRU Signature l2-Norm Guard | attack | [c673_fndsa_falcon_ntru_norm_guard.py](../../../../challenges/c673_fndsa_falcon_ntru_norm_guard.py) |
| `C674` | SSH PQ-Hybrid sntrup761x25519-sha512 All-Zero & Downgrade Guard | attack | [c674_ssh_pq_hybrid_sntrup761_guard.py](../../../../challenges/c674_ssh_pq_hybrid_sntrup761_guard.py) |
| `C675` | Quantum Surface-Code Syndrome-Decoding Threshold Guard | attack | [c675_surface_code_syndrome_threshold_guard.py](../../../../challenges/c675_surface_code_syndrome_threshold_guard.py) |
| `C676` | PQC Hybrid TLS 1.3 KeyShare Concatenation Order Guard | attack | [c676_pqc_hybrid_tls_keyshare_order_guard.py](../../../../challenges/c676_pqc_hybrid_tls_keyshare_order_guard.py) |
| `C677` | ML-KEM (FIPS 203) Encapsulation-Key Modulus Check Guard | attack | [c677_mlkem_ek_modulus_check_guard.py](../../../../challenges/c677_mlkem_ek_modulus_check_guard.py) |
| `C678` | ML-DSA (FIPS 204) Hedged-Randomness Guard | attack | [c678_mldsa_hedged_randomness_guard.py](../../../../challenges/c678_mldsa_hedged_randomness_guard.py) |
| `C679` | SLH-DSA (FIPS 205) Hypertree PK.root Binding Guard | attack | [c679_slhdsa_ht_root_binding_guard.py](../../../../challenges/c679_slhdsa_ht_root_binding_guard.py) |
| `C680` | FrodoKEM Matrix A Row-Index Domain-Separation Guard | attack | [c680_frodokem_matrix_a_domain_guard.py](../../../../challenges/c680_frodokem_matrix_a_domain_guard.py) |
| `C681` | Dilithium / ML-DSA SampleInBall Modulo-Bias Guard | attack | [c681_dilithium_sampleinball_bias.py](../../../../challenges/c681_dilithium_sampleinball_bias.py) |
| `C735` | Dilithium z-Norm Omission Forgery | attack | [c735_dilithium_z_norm_omission_forgery.py](../../../../challenges/c735_dilithium_z_norm_omission_forgery.py) |
| `C741` | LMS / HSS Leaf-Index Exhaustion & Wrap-Around Reuse | attack | [c741_lms_hss_index_exhaustion.py](../../../../challenges/c741_lms_hss_index_exhaustion.py) |
| `C752` | ML-KEM FO Re-Encryption Skip Attack | attack | [c752_mlkem_fo_reencryption_skip.py](../../../../challenges/c752_mlkem_fo_reencryption_skip.py) |
| `C753` | ML-DSA c_tilde == H(mu \\|\\| w_1) Omission Forgery | attack | [c753_mldsa_ctilde_omission_forgery.py](../../../../challenges/c753_mldsa_ctilde_omission_forgery.py) |

## medium (49)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C682` | Shor's Period-Finding Semiprime Factorization | attack | [c682_shor_and_resources.py](../../../../challenges/c682_shor_and_resources.py) |
| `C683` | Cayley-Tensor Quantum LDPC Stabilizer Commutation Guard | attack | [c683_cayley_tensor_qubit.py](../../../../challenges/c683_cayley_tensor_qubit.py) |
| `C684` | ML-KEM Fujisaki-Okamoto Implicit Rejection vs Explicit Error Oracle | attack | [c684_mlkem_fo_implicit_rejection.py](../../../../challenges/c684_mlkem_fo_implicit_rejection.py) |
| `C685` | RLWE Decryption-Failure Reaction Key Recovery | attack | [c685_rlwe_decryption_failure_reaction.py](../../../../challenges/c685_rlwe_decryption_failure_reaction.py) |
| `C686` | SPHINCS+ FORS Few-Time Signature (FTS) Reuse Degradation | attack | [c686_sphincs_fors_fts_degradation.py](../../../../challenges/c686_sphincs_fors_fts_degradation.py) |
| `C687` | NTRU Odlyzko Meet-in-the-Middle Sparse Ternary Key Recovery | attack | [c687_ntru_odlyzko_mitm_sparse.py](../../../../challenges/c687_ntru_odlyzko_mitm_sparse.py) |
| `C688` | CKKS Li-Micciancio IND-CPA-D Key Recovery | attack | [c688_ckks_li_micciancio_key_recovery.py](../../../../challenges/c688_ckks_li_micciancio_key_recovery.py) |
| `C689` | UOV Oil-Subspace Linearization (Kipnis-Shamir) | attack | [c689_uov_oil_subspace_linearization.py](../../../../challenges/c689_uov_oil_subspace_linearization.py) |
| `C690` | Falcon Discrete-Gaussian Skew Key Recovery | attack | [c690_falcon_gaussian_skew_recovery.py](../../../../challenges/c690_falcon_gaussian_skew_recovery.py) |
| `C691` | ML-KEM FIPS 203 Encapsulation Key Modulus Check Bypass | attack | [c691_mlkem_fips203_modulus_check.py](../../../../challenges/c691_mlkem_fips203_modulus_check.py) |
| `C692` | ML-DSA (Dilithium) Infinity-Norm Check Omission Forgery | attack | [c692_mldsa_norm_check_forgery.py](../../../../challenges/c692_mldsa_norm_check_forgery.py) |
| `C693` | LWE CPA Bit-Flip Malleability vs Fujisaki-Okamoto CCA2 | attack | [c693_lwe_cpa_bitflip_vs_fo_cca.py](../../../../challenges/c693_lwe_cpa_bitflip_vs_fo_cca.py) |
| `C694` | ML-KEM CBD Noise-Bias Key Recovery | attack | [c694_mlkem_cbd_noise_bias.py](../../../../challenges/c694_mlkem_cbd_noise_bias.py) |
| `C695` | Ring-LWE Cyclic X^N - 1 Evaluation-at-1 Leak | attack | [c695_ring_lwe_cyclic_eval_leak.py](../../../../challenges/c695_ring_lwe_cyclic_eval_leak.py) |
| `C696` | ML-DSA Missing c_tilde == H(mu \\|\\| w_1) Check Forgery | attack | [c696_mldsa_missing_ctilde_check.py](../../../../challenges/c696_mldsa_missing_ctilde_check.py) |
| `C697` | NTRU Non-Invertible f in NTT Slot Key-Leakage Guard | attack | [c697_ntru_noninvertible_f_ntt.py](../../../../challenges/c697_ntru_noninvertible_f_ntt.py) |
| `C698` | Kyber / ML-KEM FO Implicit-Rejection Oracle | attack | [c698_kyber_fo_implicit_rejection_oracle.py](../../../../challenges/c698_kyber_fo_implicit_rejection_oracle.py) |
| `C699` | CKKS FHE Li-Micciancio Key Recovery | attack | [c699_ckks_fhe_li_micciancio_key_recovery.py](../../../../challenges/c699_ckks_fhe_li_micciancio_key_recovery.py) |
| `C700` | GGH / NTRUSign Parallelepiped Signature Key-Leakage (Nguyen-Regev) | attack | [c700_falcon_ggh_parallelepiped_signature_leak.py](../../../../challenges/c700_falcon_ggh_parallelepiped_signature_leak.py) |
| `C701` | BIKE QC-MDPC Decoding-Failure GJS Oracle Attack | attack | [c701_bike_qc_mdpc_decoding_failure_gjs_oracle.py](../../../../challenges/c701_bike_qc_mdpc_decoding_failure_gjs_oracle.py) |
| `C702` | UOV Multivariate Oil-Subspace Linearization Leak | attack | [c702_uov_multivariate_oil_subspace_linear_leak.py](../../../../challenges/c702_uov_multivariate_oil_subspace_linear_leak.py) |
| `C703` | Quantum Grover Amplitude Amplification O(sqrt(N)) Search | attack | [c703_quantum_grover_amplitude_amplification_sqrt_search.py](../../../../challenges/c703_quantum_grover_amplitude_amplification_sqrt_search.py) |
| `C704` | Cosmos IBC Light Client Untrusted Header Forgery | attack | [c704_cosmos_ibc_light_client_untrusted_header.py](../../../../challenges/c704_cosmos_ibc_light_client_untrusted_header.py) |
| `C705` | Dilithium / ML-DSA Hint-Weight Overflow Guard | attack | [c705_dilithium_mldsa_hint_weight_overflow.py](../../../../challenges/c705_dilithium_mldsa_hint_weight_overflow.py) |
| `C706` | SPHINCS+ / SLH-DSA FORS Few-Time Reuse Degradation | attack | [c706_sphincs_slh_dsa_fors_few_time_reuse.py](../../../../challenges/c706_sphincs_slh_dsa_fors_few_time_reuse.py) |
| `C707` | HQC Decryption-Failure Amplification Reaction Attack | attack | [c707_hqc_decryption_failure_amplification.py](../../../../challenges/c707_hqc_decryption_failure_amplification.py) |
| `C708` | FHE TFHE Bootstrapping LUT Noise-Drift Overflow | attack | [c708_fhe_tfhe_bootstrapping_lut_noise.py](../../../../challenges/c708_fhe_tfhe_bootstrapping_lut_noise.py) |
| `C709` | Quantum Shor Period-Finding Modular Order Factorization | attack | [c709_quantum_shor_period_finding_modular_order.py](../../../../challenges/c709_quantum_shor_period_finding_modular_order.py) |
| `C710` | PQC UOV Kipnis-Shamir Oil-Subspace Recovery | attack | [c710_pqc_uov_kipnis_shamir_oil_subspace.py](../../../../challenges/c710_pqc_uov_kipnis_shamir_oil_subspace.py) |
| `C711` | PQC NTRU Overstretched-Modulus Subfield Norm Leak | attack | [c711_pqc_ntru_overstretched_subfield_norm_leak.py](../../../../challenges/c711_pqc_ntru_overstretched_subfield_norm_leak.py) |
| `C712` | PQC Ring-LWE Non-Spherical Error-Bias Distinguisher | attack | [c712_pqc_rlwe_non_spherical_error_bias_distinguisher.py](../../../../challenges/c712_pqc_rlwe_non_spherical_error_bias_distinguisher.py) |
| `C713` | FHE CKKS IND-CPA-D Approximate Key Recovery | attack | [c713_fhe_ckks_ind_cpad_approximate_key_recovery.py](../../../../challenges/c713_fhe_ckks_ind_cpad_approximate_key_recovery.py) |
| `C714` | Hybrid KEM Combiner Confusion Attack | attack | [c714_hybrid_kem_combiner_confusion_attack.py](../../../../challenges/c714_hybrid_kem_combiner_confusion_attack.py) |
| `C715` | ML-DSA (FIPS 204) Context-String Stripping Attack | attack | [c715_ml_dsa_context_stripping_attack.py](../../../../challenges/c715_ml_dsa_context_stripping_attack.py) |
| `C716` | CKKS Approximate-Decryption Key Recovery | attack | [c716_ckks_approx_decryption_key_recovery_attack.py](../../../../challenges/c716_ckks_approx_decryption_key_recovery_attack.py) |
| `C717` | BFV Noise-Budget Overflow Attack | attack | [c717_bfv_noise_budget_overflow_attack.py](../../../../challenges/c717_bfv_noise_budget_overflow_attack.py) |
| `C718` | ML-KEM FO Re-Encryption Skip Attack | attack | [c718_mlkem_fo_reencryption_skip_attack.py](../../../../challenges/c718_mlkem_fo_reencryption_skip_attack.py) |
| `C719` | ML-DSA z-Norm Bound Omission Attack | attack | [c719_mldsa_z_norm_bound_omission_attack.py](../../../../challenges/c719_mldsa_z_norm_bound_omission_attack.py) |
| `C720` | Kyber / ML-KEM ek Coefficient Overflow in NTT | attack | [c720_kyber_ek_coeff_overflow_ntt.py](../../../../challenges/c720_kyber_ek_coeff_overflow_ntt.py) |
| `C721` | FrodoKEM seed_A Reuse Precomputation Attack | attack | [c721_frodokem_seeda_reuse_precomp_attack.py](../../../../challenges/c721_frodokem_seeda_reuse_precomp_attack.py) |
| `C722` | NTRU Ternary Decryption-Failure Oracle Attack | attack | [c722_ntru_ternary_dec_failure_oracle_attack.py](../../../../challenges/c722_ntru_ternary_dec_failure_oracle_attack.py) |
| `C736` | Dilithium Hedged vs Deterministic Nonce Fault Correlation | attack | [c736_dilithium_hedged_vs_deterministic_nonce.py](../../../../challenges/c736_dilithium_hedged_vs_deterministic_nonce.py) |
| `C739` | SPHINCS+ FORS Few-Time Signature Forgery | attack | [c739_sphincs_fors_few_time_forgery.py](../../../../challenges/c739_sphincs_fors_few_time_forgery.py) |
| `C740` | XMSS / WOTS+ Stateful Leaf-Index Reuse Forgery | attack | [c740_xmss_hypertree_leaf_forgery.py](../../../../challenges/c740_xmss_hypertree_leaf_forgery.py) |
| `C746` | FrodoKEM seed_A Reuse Precomputation Attack | attack | [c746_frodokem_seeda_reuse_precomp.py](../../../../challenges/c746_frodokem_seeda_reuse_precomp.py) |
| `C747` | NTRU Ternary Decryption-Failure Oracle Attack | attack | [c747_ntru_ternary_dec_failure_oracle.py](../../../../challenges/c747_ntru_ternary_dec_failure_oracle.py) |
| `C749` | UOV Oil-Subspace Recovery (Kipnis-Shamir) | attack | [c749_uov_oil_subspace_recovery.py](../../../../challenges/c749_uov_oil_subspace_recovery.py) |
| `C754` | PQC Hybrid Combiner Downgrade Attack | attack | [c754_pqc_hybrid_combiner_downgrade.py](../../../../challenges/c754_pqc_hybrid_combiner_downgrade.py) |
| `C758` | Ring-LWE Error-Distribution Skew Distinguisher | attack | [c758_ring_lwe_error_distribution_skew.py](../../../../challenges/c758_ring_lwe_error_distribution_skew.py) |

## hard (15)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C723` | ML-KEM FO Implicit Rejection vs Explicit Error Oracle | attack | [c723_mlkem_fo_implicit_rejection.py](../../../../challenges/c723_mlkem_fo_implicit_rejection.py) |
| `C724` | FrodoKEM Decryption-Failure Oracle Reaction Attack | attack | [c724_frodokem_decryption_failure_oracle.py](../../../../challenges/c724_frodokem_decryption_failure_oracle.py) |
| `C727` | LWE BKW + Modulus-Switching Dimension Reduction | attack | [c727_lwe_bkw_modulus_switching.py](../../../../challenges/c727_lwe_bkw_modulus_switching.py) |
| `C728` | LWE Arora-Ge Small-Noise Algebraic Linearization | attack | [c728_lwe_arora_ge_small_noise.py](../../../../challenges/c728_lwe_arora_ge_small_noise.py) |
| `C729` | Ring-LWE Subfield / Overstretched-Modulus Attack | attack | [c729_rlwe_subfield_attack.py](../../../../challenges/c729_rlwe_subfield_attack.py) |
| `C730` | Kyber / ML-KEM Decapsulation-Failure Key Recovery | attack | [c730_kyber_decapsulation_failure_key_recovery.py](../../../../challenges/c730_kyber_decapsulation_failure_key_recovery.py) |
| `C732` | Kyber Compression Rounding Chosen-Ciphertext Oracle | attack | [c732_kyber_compression_rounding_chosen_ct.py](../../../../challenges/c732_kyber_compression_rounding_chosen_ct.py) |
| `C733` | Kyber NTT Coefficient Overflow Guard | attack | [c733_kyber_ntt_coefficient_overflow.py](../../../../challenges/c733_kyber_ntt_coefficient_overflow.py) |
| `C738` | Falcon / GGH Parallelepiped Signature Leak | attack | [c738_falcon_ggh_parallelepiped_leak.py](../../../../challenges/c738_falcon_ggh_parallelepiped_leak.py) |
| `C744` | HQC Decryption-Failure Oracle Reaction Attack | attack | [c744_hqc_decryption_failure_oracle.py](../../../../challenges/c744_hqc_decryption_failure_oracle.py) |
| `C745` | BIKE MDPC Decoder Iteration-Count Timing Leak | attack | [c745_bike_mdpc_decoder_iteration_leak.py](../../../../challenges/c745_bike_mdpc_decoder_iteration_leak.py) |
| `C748` | MAYO Oil-Subspace Linearisation Attack | attack | [c748_mayo_oil_subspace_linearisation.py](../../../../challenges/c748_mayo_oil_subspace_linearisation.py) |
| `C751` | Lattice Sieving (BDGL) Cost Model & BKZ Blocksize Gate | attack | [c751_lattice_sieving_cost_model.py](../../../../challenges/c751_lattice_sieving_cost_model.py) |
| `C755` | LWE Dual-Lattice Distinguisher (BKZ) | attack | [c755_lwe_dual_distinguisher_bkz.py](../../../../challenges/c755_lwe_dual_distinguisher_bkz.py) |
| `C756` | NTRU Hybrid MITM + Lattice Reduction Attack | attack | [c756_ntru_hybrid_mitm_lattice.py](../../../../challenges/c756_ntru_hybrid_mitm_lattice.py) |

## advanced (8)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C725` | LWE Primal uSVP Attack via Kannan Embedding & LLL/BKZ | attack | [c725_lwe_primal_usvp_bkz_n80.py](../../../../challenges/c725_lwe_primal_usvp_bkz_n80.py) |
| `C726` | LWE Dual-Lattice Distinguisher Advantage | attack | [c726_lwe_dual_attack_advantage.py](../../../../challenges/c726_lwe_dual_attack_advantage.py) |
| `C731` | KyberSlash Non-Constant-Time Division Timing Side-Channel | attack | [c731_kyberslash_division_timing.py](../../../../challenges/c731_kyberslash_division_timing.py) |
| `C734` | Dilithium Hint-Bias Key Recovery | attack | [c734_dilithium_hint_bias_key_recovery.py](../../../../challenges/c734_dilithium_hint_bias_key_recovery.py) |
| `C742` | Classic McEliece Stern Information-Set Decoding (ISD) | attack | [c742_mceliece_stern_isd_complexity.py](../../../../challenges/c742_mceliece_stern_isd_complexity.py) |
| `C743` | McEliece GJS Reaction Key-Recovery Attack | attack | [c743_mceliece_gjs_reaction_key_recovery.py](../../../../challenges/c743_mceliece_gjs_reaction_key_recovery.py) |
| `C757` | Falcon NTRU Gram-Schmidt Norm / Float-Drift Leak | attack | [c757_falcon_ntru_gram_schmidt_leak.py](../../../../challenges/c757_falcon_ntru_gram_schmidt_leak.py) |
| `C759` | Module-LWE (MLWE) Module-Rank Reduction Attack | attack | [c759_mlwe_module_rank_reduction.py](../../../../challenges/c759_mlwe_module_rank_reduction.py) |

## extra (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C737` | Falcon GPV Floating-Point Drift Key Recovery | attack | [c737_falcon_gpv_float_drift_key_recovery.py](../../../../challenges/c737_falcon_gpv_float_drift_key_recovery.py) |
| `C750` | SQIsign Quaternion Norm & Backtracking Recovery | attack | [c750_sqisign_quaternion_norm_recovery.py](../../../../challenges/c750_sqisign_quaternion_norm_recovery.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
