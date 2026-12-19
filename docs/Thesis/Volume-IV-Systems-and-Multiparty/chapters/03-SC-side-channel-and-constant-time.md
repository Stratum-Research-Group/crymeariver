# Chapter 3 · `SC` — Side-channel and constant-time failures

**Volume IV** · chapter 3 of 6 · block `SC` · `C1035`–`C1117` · 83 items

Domain as the registry defines it: Side-channel and constant-time failures.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/HARDWARE_AND_SIDECHANNELS.md](../../../../docs/HARDWARE_AND_SIDECHANNELS.md) · [docs/FORMAL_VERIFICATION_AND_CT_ASM.md](../../../../docs/FORMAL_VERIFICATION_AND_CT_ASM.md)

Tiers present: easy 24 · medium 51 · hard 6 · advanced 1 · extra 1

Tiers absent: none

Kind: attack 17 · model 66

## easy (24)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1035` | Expanded C++20 Constant-Time Assembly Gate (21 Scalar Symbols, 0 jcc) | model | [c1035_ct_asm_expanded_symbol_gate.py](../../../../challenges/c1035_ct_asm_expanded_symbol_gate.py) |
| `C1036` | Lucky13 MAC-then-Encrypt Padding-Length Compression-Block Timing | model | [c1036_aes_cbc_lucky13_mac_then_encrypt_timing.py](../../../../challenges/c1036_aes_cbc_lucky13_mac_then_encrypt_timing.py) |
| `C1037` | ECDSA LadderLeak Sub-1-Bit Nonce Bias Fourier Recovery | model | [c1037_ecdsa_ladderleak_1bit_nonce_fourier.py](../../../../challenges/c1037_ecdsa_ladderleak_1bit_nonce_fourier.py) |
| `C1038` | Tor v3 Onion Service Periodic Key Blinding Unlinkability | model | [c1038_tor_onion_v3_key_blinding_unlinkability.py](../../../../challenges/c1038_tor_onion_v3_key_blinding_unlinkability.py) |
| `C1039` | Compiler-Introduced Branching (`cmov` -> `jcc`) vs. Value-Barrier CT Gate | model | [c1039_ct_compiler_cmov_to_jcc_value_barrier.py](../../../../challenges/c1039_ct_compiler_cmov_to_jcc_value_barrier.py) |
| `C1040` | Certificate Transparency Missing SCT Split-View Defense | model | [c1040_ct_log_missing_sct_split_view.py](../../../../challenges/c1040_ct_log_missing_sct_split_view.py) |
| `C1041` | BFT Consensus Double-Sign Equivocation Slashing Proof | model | [c1041_bft_consensus_equivocation_slashing_proof.py](../../../../challenges/c1041_bft_consensus_equivocation_slashing_proof.py) |
| `C1042` | C1042 [MODEL]: GoFetch / DMP Data-Memory-Dependent Prefetcher Guard. | model | [c1042_gofetch_dmp_pointer_blinding_guard.py](../../../../challenges/c1042_gofetch_dmp_pointer_blinding_guard.py) |
| `C1043` | C1043 [MODEL]: KyberSlash Constant-Time Barrett Division-Free Compression Guard. | model | [c1043_kyberslash_ct_div_guard.py](../../../../challenges/c1043_kyberslash_ct_div_guard.py) |
| `C1044` | C1044 [MODEL]: ML-DSA (FIPS 204) Constant-Time \\|\\|z\\|\\|_inf Norm-Bound Check Guard. | model | [c1044_mldsa_rejection_bound_ct_guard.py](../../../../challenges/c1044_mldsa_rejection_bound_ct_guard.py) |
| `C1045` | C1045 [MODEL]: BIKE QC-MDPC Constant-Time Fixed-Iteration Decoder Guard. | model | [c1045_bike_qc_mdpc_ct_decoder_guard.py](../../../../challenges/c1045_bike_qc_mdpc_ct_decoder_guard.py) |
| `C1046` | C1046 [MODEL]: HQC Fujisaki-Okamoto Constant-Time Re-Encryption & Implicit Rejection Guard. | model | [c1046_hqc_fo_reencrypt_ct_guard.py](../../../../challenges/c1046_hqc_fo_reencrypt_ct_guard.py) |
| `C1047` | C1047 [MODEL]: NTRU Constant-Time Polynomial Multiplication Guard. | model | [c1047_ntru_ct_poly_mul_guard.py](../../../../challenges/c1047_ntru_ct_poly_mul_guard.py) |
| `C1048` | C1048 [MODEL]: Constant-Time Secret-Buffer Zeroization (`explicit_bzero` / `memzero`) Guard. | model | [c1048_ct_constant_time_memzero_guard.py](../../../../challenges/c1048_ct_constant_time_memzero_guard.py) |
| `C1049` | Compiler -O2 constant-time branch elimination vs bitwise mask select. | model | [c1049_compiler_o2_ct_branch_elimination.py](../../../../challenges/c1049_compiler_o2_ct_branch_elimination.py) |
| `C1050` | IEEE-754 subnormal floating-point timing leak vs fixed-point guard. | model | [c1050_ieee754_subnormal_timing_leak.py](../../../../challenges/c1050_ieee754_subnormal_timing_leak.py) |
| `C1051` | ECDSA Minerva nonce k bitlength timing bias attack. | model | [c1051_ecdsa_minerva_k_bitlength_bias.py](../../../../challenges/c1051_ecdsa_minerva_k_bitlength_bias.py) |
| `C1052` | ECDSA LadderLeak sub-bit Fourier bias attack. | model | [c1052_ecdsa_ladderleak_fourier_bias.py](../../../../challenges/c1052_ecdsa_ladderleak_fourier_bias.py) |
| `C1053` | Hardware div early-exit timing leak vs Barrett constant-time reduction. | model | [c1053_div_early_exit_timing_leak.py](../../../../challenges/c1053_div_early_exit_timing_leak.py) |
| `C1054` | Zero-value multiplication fast-path timing leak attack. | model | [c1054_zero_value_mul_fastpath.py](../../../../challenges/c1054_zero_value_mul_fastpath.py) |
| `C1055` | Classic McEliece Berlekamp-Massey syndrome-decoding timing leak. | model | [c1055_mceliece_berlekamp_massey_timing.py](../../../../challenges/c1055_mceliece_berlekamp_massey_timing.py) |
| `C1056` | BIKE QC-MDPC Bit-Flipping decoder iteration-count timing leak. | model | [c1056_bike_mdpc_decoder_iter_timing.py](../../../../challenges/c1056_bike_mdpc_decoder_iter_timing.py) |
| `C1057` | NaN-boxing type-confusion attack vs strict 16-bit tag check. | model | [c1057_nan_boxing_type_confusion_timing.py](../../../../challenges/c1057_nan_boxing_type_confusion_timing.py) |
| `C1058` | L1D cache-bank conflict timing leak vs bank-uniform access. | model | [c1058_cache_bank_4k_conflict_timing.py](../../../../challenges/c1058_cache_bank_4k_conflict_timing.py) |

## medium (51)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1059` | RSA Blinding Side-Channel Mitigation Demo. | model | [c1059_rsa_blinding.py](../../../../challenges/c1059_rsa_blinding.py) |
| `C1060` | Constant-Time C++20 AES S-Box Lookup (`c_sbox_ct_lookup`) Verification. | model | [c1060_ct_sbox_lookup.py](../../../../challenges/c1060_ct_sbox_lookup.py) |
| `C1061` | Constant-Time C++20 `c_select_u64_ct` Conditional-Select Kernel. | model | [c1061_ct_select_u64.py](../../../../challenges/c1061_ct_select_u64.py) |
| `C1062` | Constant-Time C++20 `c_ct_cswap_u64` Conditional-Swap Kernel Verification. | model | [c1062_ct_cswap_u64.py](../../../../challenges/c1062_ct_cswap_u64.py) |
| `C1063` | Constant-Time C++20 `c_add_mod64_ct` & `c_sub_mod64_ct` Verification. | model | [c1063_ct_add_sub_mod64.py](../../../../challenges/c1063_ct_add_sub_mod64.py) |
| `C1064` | Constant-Time C++20 `c_mul_mod64_ct` & `c_inv_mod64_ct` (Fermat Inversion). | model | [c1064_ct_mul_inv_mod64.py](../../../../challenges/c1064_ct_mul_inv_mod64.py) |
| `C1065` | Constant-Time C++20 `c_ct_eq_u64` & `c_ct_lt_u64` Comparison Kernels. | model | [c1065_ct_eq_lt_u64.py](../../../../challenges/c1065_ct_eq_lt_u64.py) |
| `C1066` | Constant-Time C++20 `c_ct_zero_u64` & `c_ct_nonzero_u64` Predicates. | model | [c1066_ct_zero_nonzero.py](../../../../challenges/c1066_ct_zero_nonzero.py) |
| `C1067` | Volatile Secure Memory Zeroization (c_ct_memzero) | model | [c1067_ct_memzero.py](../../../../challenges/c1067_ct_memzero.py) |
| `C1068` | Constant-Time Conditional Buffer Copy (c_ct_memcpy_if) | model | [c1068_ct_memcpy_if.py](../../../../challenges/c1068_ct_memcpy_if.py) |
| `C1069` | Constant-Time Conditional Byte-Buffer Swap (c_ct_cswap_bytes) | model | [c1069_ct_cswap_bytes.py](../../../../challenges/c1069_ct_cswap_bytes.py) |
| `C1070` | Constant-Time C++20 min/max on uint64_t (c_ct_min_u64 / c_ct_max_u64) | model | [c1070_ct_minmax_u64.py](../../../../challenges/c1070_ct_minmax_u64.py) |
| `C1071` | Constant-Time UB-Free 64-Bit Bit Rotations (c_ct_rotl64 / c_ct_rotr64) | model | [c1071_ct_rotate_u64.py](../../../../challenges/c1071_ct_rotate_u64.py) |
| `C1072` | Constant-Time SWAR 64-Bit Byte-Swap & Popcount (c_ct_bswap64 / popcount64) | model | [c1072_ct_bswap_popcount64.py](../../../../challenges/c1072_ct_bswap_popcount64.py) |
| `C1073` | Constant-Time UB-Free 64-Bit CLZ & CTZ (c_ct_clz64 / c_ct_ctz64) | model | [c1073_ct_clz_ctz64.py](../../../../challenges/c1073_ct_clz_ctz64.py) |
| `C1074` | Constant-Time 64-Bit abs_diff & sat_sub (c_ct_abs_diff_u64 / sat_sub_u64) | model | [c1074_ct_absdiff_satsub_u64.py](../../../../challenges/c1074_ct_absdiff_satsub_u64.py) |
| `C1075` | ECDSA LadderLeak — Sub-Byte (3-Bit MSB) Biased Nonce HNP Recovery | model | [c1075_ecdsa_ladderleak_hnp_lll.py](../../../../challenges/c1075_ecdsa_ladderleak_hnp_lll.py) |
| `C1076` | TLS 1.2 Lucky13 MAC-then-Encrypt Block-Boundary Oracle vs. Encrypt-then-MAC | model | [c1076_lucky13_mte_block_oracle.py](../../../../challenges/c1076_lucky13_mte_block_oracle.py) |
| `C1077` | Minerva (CVE-2019-1547) — ECDSA Nonce Bit-Length Timing Side-Channel | model | [c1077_minerva_cve_2019_1547.py](../../../../challenges/c1077_minerva_cve_2019_1547.py) |
| `C1078` | Code-Based (HQC / McEliece) Early-Exit Syndrome-Weight Timing Oracle | model | [c1078_hqc_syndrome_timing_oracle.py](../../../../challenges/c1078_hqc_syndrome_timing_oracle.py) |
| `C1079` | Certificate Transparency (CT) Missing Pinned Log-Key SCT Forgery | model | [c1079_ct_sct_unpinned_log_forgery.py](../../../../challenges/c1079_ct_sct_unpinned_log_forgery.py) |
| `C1080` | Constant-Time C++20 Kyber/ML-KEM Barrett Reduction (q=3329) | model | [c1080_ct_barrett_kyber_mod_reduce.py](../../../../challenges/c1080_ct_barrett_kyber_mod_reduce.py) |
| `C1081` | Compiler-Safe C++20 Secure Zeroization Kernel (Anti-DSE) | model | [c1081_ct_secure_zeroize_dead_store.py](../../../../challenges/c1081_ct_secure_zeroize_dead_store.py) |
| `C1082` | Branchless C++20 Constant-Time 64-bit Comparators & Clamping | model | [c1082_ct_select_u64_cmov_mask.py](../../../../challenges/c1082_ct_select_u64_cmov_mask.py) |
| `C1083` | Constant-Time C++20 Kyber/ML-KEM NTT Butterfly Kernel | model | [c1083_ct_poly_ntt_butterfly_kyber.py](../../../../challenges/c1083_ct_poly_ntt_butterfly_kyber.py) |
| `C1084` | Constant-Time C++20 Dilithium/ML-DSA Modular Reduction (q=8380417) | model | [c1084_ct_dilithium_mod_reduce.py](../../../../challenges/c1084_ct_dilithium_mod_reduce.py) |
| `C1085` | Constant-Time C++20 Table-Free AES GF(2^8) Multiplication | model | [c1085_ct_gf256_aes_mul.py](../../../../challenges/c1085_ct_gf256_aes_mul.py) |
| `C1086` | Constant-Time C++20 ChaCha20 ARX Quarter-Round (RFC 8439) | model | [c1086_ct_chacha20_quarter_round.py](../../../../challenges/c1086_ct_chacha20_quarter_round.py) |
| `C1087` | Constant-Time C++20 X25519 Scalar Clamping (RFC 7748) | model | [c1087_ct_x25519_scalar_clamp.py](../../../../challenges/c1087_ct_x25519_scalar_clamp.py) |
| `C1088` | Constant-Time C++20 Conditional Byte-Array Copy (`c_ct_cmov_bytes`) | model | [c1088_ct_cmov_bytes_mask.py](../../../../challenges/c1088_ct_cmov_bytes_mask.py) |
| `C1089` | Constant-Time C++20 64-bit Parity (`c_ct_parity_u64`) | model | [c1089_ct_parity_u64_branchless.py](../../../../challenges/c1089_ct_parity_u64_branchless.py) |
| `C1090` | Constant-Time C++20 Signed 64-bit `abs` (`c_ct_abs_i64`) | model | [c1090_ct_abs_i64_branchless.py](../../../../challenges/c1090_ct_abs_i64_branchless.py) |
| `C1091` | Constant-Time C++20 FIPS 180-4 SHA-256 Round Step | model | [c1091_ct_sha256_round_step.py](../../../../challenges/c1091_ct_sha256_round_step.py) |
| `C1092` | Constant-Time C++20 Keccak-f[1600] Chi Nonlinear Row Step | model | [c1092_ct_keccak_chi_row.py](../../../../challenges/c1092_ct_keccak_chi_row.py) |
| `C1093` | Constant-Time C++20 64-bit Bit-Reversal (`c_ct_bitrev64`) | model | [c1093_ct_bitrev_bswap64.py](../../../../challenges/c1093_ct_bitrev_bswap64.py) |
| `C1094` | Constant-Time C++20 Conditional Modular Negation (`c_ct_cneg_mod64`) | model | [c1094_ct_cneg_mod64.py](../../../../challenges/c1094_ct_cneg_mod64.py) |
| `C1095` | 8-Bit Truncated MAC Online Forgery (1/256 Success) | attack | [c1095_hmac_truncated_1byte_timing_oracle.py](../../../../challenges/c1095_hmac_truncated_1byte_timing_oracle.py) |
| `C1096` | TPM-Fail (CVE-2019-16863) Leading-Zero Nonce Timing Side-Channel | model | [c1096_tpm_fail_ecdsa_timing_leak.py](../../../../challenges/c1096_tpm_fail_ecdsa_timing_leak.py) |
| `C1097` | KyberSlash Division-Timing Oracle vs Constant-Time Barrett Reduction | attack | [c1097_kyber_slash_division_timing_oracle.py](../../../../challenges/c1097_kyber_slash_division_timing_oracle.py) |
| `C1098` | Marvin Attack (CVE-2023-46218) Constant-Time PKCS#1 v1.5 Bleichenbacher Regression | model | [c1098_rsa_marvin_pkcs1_v15_timing_oracle.py](../../../../challenges/c1098_rsa_marvin_pkcs1_v15_timing_oracle.py) |
| `C1099` | Certificate Transparency Split-View STH Equivocation Detection | model | [c1099_ct_gossip_split_view_sth_equivocation.py](../../../../challenges/c1099_ct_gossip_split_view_sth_equivocation.py) |
| `C1100` | WPA3 Dragonblood Hunt-and-Peck Iteration Timing Side-Channel | attack | [c1100_wpa3_dragonblood_timing_sidechannel.py](../../../../challenges/c1100_wpa3_dragonblood_timing_sidechannel.py) |
| `C1101` | AES T-Table Cache-Timing Side-Channel vs Constant-Time SIMD Lookup | attack | [c1101_hw_aes_cache_evict_reload_t_table.py](../../../../challenges/c1101_hw_aes_cache_evict_reload_t_table.py) |
| `C1102` | Hertzbleed DVFS Frequency-Throttling Side Channel | model | [c1102_hw_hertzbleed_dvfs_frequency_throttling_leak.py](../../../../challenges/c1102_hw_hertzbleed_dvfs_frequency_throttling_leak.py) |
| `C1103` | Constant-Time AES-NI / Bit-Sliced vs. Table-Lookup Invariant | model | [c1103_ct_aes_ni_vs_table_timing_invariant.py](../../../../challenges/c1103_ct_aes_ni_vs_table_timing_invariant.py) |
| `C1104` | C1104 [MODEL]: Falcon Half-Gaussian Sampler Timing & Constant-Time 72-Bit RCDT Scan. | model | [c1104_falcon_gaussian_sampler_timing.py](../../../../challenges/c1104_falcon_gaussian_sampler_timing.py) |
| `C1105` | AES T-table cache-line timing leak attack. | attack | [c1105_aes_t_table_cache_leak_attack.py](../../../../challenges/c1105_aes_t_table_cache_leak_attack.py) |
| `C1106` | Falcon Gaussian rejection-sampling timing leak attack. | attack | [c1106_falcon_rejection_timing_leak_attack.py](../../../../challenges/c1106_falcon_rejection_timing_leak_attack.py) |
| `C1107` | WPA3 Dragonblood SAE hunting-and-pecking timing leak attack. | attack | [c1107_wpa3_dragonblood_timing_leak_attack.py](../../../../challenges/c1107_wpa3_dragonblood_timing_leak_attack.py) |
| `C1108` | RSA blinding omission timing attack vs r^e blinding guard. | attack | [c1108_rsa_blinding_omission_timing_attack.py](../../../../challenges/c1108_rsa_blinding_omission_timing_attack.py) |
| `C1116` | Cache Prime+Probe AES T-Table / S-Box Key Recovery Attack | attack | [c1116_prime_probe_sbox.py](../../../../challenges/c1116_prime_probe_sbox.py) |

## hard (6)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1109` | Kocher-Style Differential Timing Attack on Variable-Time ModExp. | attack | [c1109_kocher_timing.py](../../../../challenges/c1109_kocher_timing.py) |
| `C1110` | HMAC Early-Exit Timing Side-Channel vs hmac.compare_digest. | attack | [c1110_hmac_timing.py](../../../../challenges/c1110_hmac_timing.py) |
| `C1111` | Constant-Time C++20 `c_memcmp_ct` Kernel Verification. | attack | [c1111_ct_memcmp.py](../../../../challenges/c1111_ct_memcmp.py) |
| `C1112` | ElGamal Multiplicative Homomorphism — IND-CCA2 Chosen-Ciphertext Oracle | attack | [c1112_elgamal_cca_blinding_oracle.py](../../../../challenges/c1112_elgamal_cca_blinding_oracle.py) |
| `C1113` | Minerva (CVE-2019-1547) ECDSA Nonce Bit-Length Timing HNP | attack | [c1113_ecdsa_minerva_bitlength_timing_hnp.py](../../../../challenges/c1113_ecdsa_minerva_bitlength_timing_hnp.py) |
| `C1115` | Single-Trace Simple Power / EM Template Attack (SMA) | attack | [c1115_sma_single_trace_template.py](../../../../challenges/c1115_sma_single_trace_template.py) |

## advanced (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1117` | Rejection-Sampling Timing Side-Channel Attack | attack | [c1117_sampler_rejection_timing.py](../../../../challenges/c1117_sampler_rejection_timing.py) |

## extra (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1114` | ASCAD Real Side-Channel Trace Evaluation (1st/2nd-order CPA + PCA Class-Mean Template). | attack | [c1114_ascad_pca.py](../../../../challenges/c1114_ascad_pca.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
