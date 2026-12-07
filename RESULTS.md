# Proper Challenges Results

Generated automatically by `challenges/run_all.py` at `452f45a` (2026-12-07 11:54 UTC).

| Script | Observed Output |
| :--- | :--- |
| `challenges/c1_c2a_verify.py` | `[PASS] C1: RSA-896 (896 bits): PASS (25.86 ms)` |
| `challenges/c1_c2a_verify.py` | `[PASS] C2A: RSA-250 (829 bits): PASS (19.86 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[OK] C2B 35-bit (11 digits): 17183539171 -> 131101 x 131071 (0.15 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[OK] C2B 48-bit (15 digits): 281475647799167 -> 16777259 x 16777213 (0.32 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[OK] C2B 60-bit (19 digits): 1152921470247108503 -> 1073741827 x 1073741789 (4.48 ms)` |
| `challenges/c3_batch_gcd.py` | `[SKIP] challenges/c3_batch_gcd.py: skipped in --fast mode` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.20): 20/20 recovered (2.7 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.25): 9/20 recovered (12.6 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.28): 0/20 recovered (21.1 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.30): 0/20 recovered (39.9 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.33): 0/20 recovered (27.6 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.40): 0/20 recovered (20.8 ms)` |
| `challenges/c5_hnp_fpylll_grid.py` | `[OK] C5 P-256 (b=32, m= 14): 10/10 recovered (54.0 ms)` |
| `challenges/c5_hnp_fpylll_grid.py` | `[OK] C5 P-256 (b= 0, m= 50): 0/10 recovered (3344.2 ms)` |
| `challenges/c6_ecdsa_nonce_reuse.py` | `[OK] C6 P-256: recovered=1000/1000, neg_ctrl=0/1000 (313.3 ms)` |
| `challenges/c6_ecdsa_nonce_reuse.py` | `[OK] C6 P-384: recovered=1000/1000, neg_ctrl=0/1000 (2510.9 ms)` |
| `challenges/c7_coppersmith.sage` | `[SKIP] challenges/c7_coppersmith.sage: skipped in --fast mode` |
| `challenges/c8_hastad_broadcast.py` | `[OK] C8 Hastad (e=3, 2048-bit): unpadded=200/200, oaep_ctrl=0/200 (4450.6 ms)` |
| `challenges/c9_crt_fault.py` | `[OK] C9 Bellcore CRT Fault (2048-bit): recovered=1000/1000, guarded_ctrl=0/1000 (6257.4 ms)` |
| `challenges/c10_bleichenbacher.py` | `[OK] C10 Bleichenbacher (256-bit): 1/1 recovered | queries median=6552, max=6552 (734.8 ms)` |
| `challenges/c11_ascad_pca.py` | `[OK] C11 ASCAD 1st-Order CPA (2000 traces, byte=2): key_rank=97/256` |
| `challenges/c11_ascad_pca.py` | `[OK] C11 ASCAD PCA-Template (50x2000 subsets): median_rank=186.0/256, shuffled_ctrl=144.5/256` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor Sim (N=15, a=7): 7/20 runs factored (83.3 ms)` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor Sim (N=21, a=2): 6/20 runs factored (81.6 ms)` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor Sim (N=35, a=2): 7/20 runs factored (24.9 ms)` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor State-Vector QFT (N=143, Q=1024): factored 11 x 13 (6.9 ms)` |
| `challenges/c12_shor_and_resources.py` | `[OK] RSA-2048 Resource Estimate (Gidney & Ekerå, Quantum 5, 433, 2021): ~20M noisy qubits, ~8 hours.` |
| `challenges/c13_pqc_acvp.py` | `[OK] C13 ML-KEM (FIPS 203 keyGen ACVP, src=a): 75/75 computed-and-matched (206.8 ms)` |
| `challenges/c13_pqc_acvp.py` | `[OK] C13 ML-DSA (FIPS 204 keyGen ACVP, src=a): 75/75 computed-and-matched (630.0 ms)` |
| `challenges/c13_pqc_acvp.py` | `[OK] C13 SLH-DSA (FIPS 205 SHA2-128f): keyGen+sign+verify PASS, tampered_ctrl=rejected (235.5 ms)` |
| `challenges/c14_common_modulus.py` | `[OK] C14 RSA Common Modulus (2048-bit, e1=65537, e2=17): 200/200 recovered, diffmod_ctrl=0/200 (180.8 ms)` |
| `challenges/c15_pohlig_hellman.py` | `[OK] C15 Pohlig-Hellman (57-bit smooth p): 50/50 recovered, safeprime_ctrl=0/50 (10.4 ms)` |
| `challenges/c16_invalid_curve_ecdh.py` | `[OK] C16 Invalid-Curve ECDH (5 primes, 15-bit): 10/10 recovered, valid_ctrl=0/10 (4.5 ms)` |
| `challenges/c17_aes_gcm_nonce_reuse.py` | `[OK] C17 AES-GCM Nonce-Reuse: recovered GHASH H & forged valid tag, unique_nonce_ctrl=0/10 (17.9 ms)` |
| `challenges/c18_cbc_padding_oracle.py` | `[OK] C18 AES-CBC Padding Oracle: 10/10 recovered, etm_ctrl=0/10 (346.8 ms)` |
| `challenges/c19_fermat_close_primes.py` | `[OK] C19 Fermat Close-Prime (2048-bit): 10/10 factored, random_ctrl=0/10 (5885.7 ms)` |
| `challenges/c20_franklin_reiter.py` | `[OK] C20 Franklin-Reiter (2048-bit, e=3): 50/50 recovered, unrelated_ctrl=0/50 (72.4 ms)` |
| `challenges/c21_mt19937_clone.py` | `[OK] C21 MT19937 State Clone: 100/100 future 32-bit outputs predicted, csprng_ctrl=0/100 (6.34 ms)` |
| `challenges/c22_hash_length_extension.py` | `[OK] C22 SHA-256 Length-Extension: 20/20 forged, hmac_ctrl=0/20 (6.24 ms)` |
| `challenges/c23_e3_sig_forgery.py` | `[OK] C23 e=3 Sig Forgery (2048-bit): lax=20/20, strict_ctrl=0/20 (187.7 ms)` |
| `challenges/c24_lwe_bkz_ladder.py` | `[OK] C24 LWE BKZ-20 (n=20, q=3329, sigma=1): 5/5 recovered (585.2 ms)` |
| `challenges/c24_lwe_bkz_ladder.py` | `[OK] C24 LWE Large-Noise Control (n=20, sigma=200): 0/5 recovered (605.9 ms)` |
| `challenges/c24_lwe_bkz_ladder.py` | `[OK] C24 LWE Dual Attack (n=12, m=24, q=3329): lwe_dist=43/50, unif_ctrl=4/50 (324.7 ms)` |
| `challenges/c25_sha1_space_probes.py` | `[OK] C25 Space Probes: diff(1r=2.9/32, 80r=80.4/160) | ANF deg(1r=6, 4r=8/8) | Grover(N=1024)=25 iters, p=0.999, ctrl_p=0.0010 (51.3 ms)` |
| `challenges/c26_boneh_durfee.sage` | `[PASS] C26 Boneh-Durfee (512-bit, delta=0.27, seed=2026): 3/3 recovered (bounds_contain=0/3), full_d_ctrl=0/3 PASS (24383.4 ms)` |
| `challenges/c27_kocher_timing.py` | `[OK] C27 Kocher Timing (521-bit modexp): hw=1=1089 ns vs hw=16=26829 ns (ratio=24.63x), 12/16 bits recovered, ct_kernel_ratio=1.01x` |
| `challenges/c28_ecdsa_lcg_nonces.py` | `[OK] C28 ECDSA LCG Nonces (P-256, 3 sigs): 10/10 recovered, csprng_ctrl=0/10 (44.6 ms)` |
| `challenges/c29_cayley_tensor_qubit.py` | `[OK] C29 Cayley Tensor-Cell Qubit (12q, numpy-cpu): unitary_err=6.7e-16, grover_p=0.9999, quant_err=9.4e-04, symp_err=0.0e+00, e8=240, leech=196560, q8_drift=3.80/64, clifford_ghz=64q (8.6 ms)` |
| `challenges/c30_babai_cvp.py` | `[OK] C30 Babai CVP (n=12): 20/20 recovered, large_noise_ctrl=0/20, log10_defect=7.3->0.00 (12.5 ms)` |
| `challenges/c31_lwe_babai_cvp.py` | `[OK] C31 LWE-to-CVP Babai (n=10, m=20, q=3329): 10/10 recovered, large_noise_ctrl=0/10 (132.4 ms)` |
| `challenges/c32_bleichenbacher_fft_ecdsa.py` | `[PASS] C32 Bleichenbacher Fourier ECDSA (P-256, 2-bit bias, m=200): 8-bit key suffix recovered (peak=0.9030), csprng_ctrl=0.0769 PASS (1087.3 ms)` |
| `challenges/c33_coppersmith_stereotyped.sage` | `[OK] C33 Coppersmith Stereotyped (1024-bit, e=3): 64-bit=5/5 recovered, 512-bit_ctrl=0/5 (4970.7 ms)` |
| `challenges/c34_rsa_lsb_oracle.py` | `[OK] C34 RSA LSB Parity Oracle (1024-bit): 5/5 recovered, oaep_ctrl=0/5 (14690.0 ms)` |
| `challenges/c35_cbc_bitflip.py` | `[OK] C35 AES-CBC Bit-Flipping: 20/20 forged, aesgcm_ctrl=0/20 (0.8 ms)` |
| `challenges/c36_ecdsa_malleability.py` | `[OK] C36 ECDSA Malleability (P-256): 20/20 malleated-valid, low_s_ctrl=0/20 (6.7 ms)` |
| `challenges/c37_hastad_e5.py` | `[OK] C37 Hastad Broadcast (e=5, 1024-bit): 20/20 recovered, oaep_ctrl=0/20 (359.6 ms)` |
| `challenges/c38_dh_small_subgroup.py` | `[OK] C38 DH Small-Subgroup Confinement: 20/20 recovered, safe_order_ctrl=0/20 (0.7 ms)` |
| `challenges/c39_aes_ctr_nonce_reuse.py` | `[OK] C39 AES-CTR Nonce-Reuse: 50/50 recovered, unique_nonce_ctrl=0/50 (1.3 ms)` |
| `challenges/c40_weak_kdf_vs_pbkdf2.py` | `[PASS] C40 Weak KDF vs PBKDF2: SHA-256 10k crack=1.1 ms, PBKDF2(100k) 1-guess=12.1 ms (est 10k=121s) PASS (13.2 ms)` |
| `challenges/c41_weak_prng_rsa.py` | `[OK] C41 Weak-PRNG RSA Shared-Prime: 10/10 factored, urandom_ctrl=0/10 (24.2 ms)` |
| `challenges/c42_aes_ecb_distinguisher.py` | `[PASS] C42 AES-ECB IND-CPA Distinguisher: 50/50 distinguished, cbc_ctrl=0/50 PASS (0.9 ms)` |
| `challenges/c43_hmac_timing.py` | `[PASS] C43 HMAC Timing Side-Channel: naive_eq ratio=1.51x, compare_digest_ctrl=1.00x PASS (61.6 ms)` |
| `challenges/c44_shamir_feldman_vss.py` | `[OK] C44 Shamir Secret Sharing + Feldman VSS (3-of-5): 20/20 recovered, forged_vss_rejected=20/20 (0.2 ms)` |
| `challenges/c45_chacha20_poly1305_nonce_reuse.py` | `[OK] C45 ChaCha20-Poly1305 Nonce-Reuse: recovered (r, s) & forged valid tag PASS, unique_nonce_ctrl=0/10 (0.7 ms)` |
| `challenges/c46_rsa_blinding.py` | `[PASS] C46 RSA Blinding Mitigation (1024-bit): 50/50 exact unblind, unique_internal_inputs=50/50 PASS (180.0 ms)` |
| `challenges/c47_schnorr_rogue_key.py` | `[OK] C47 Schnorr Nonce-Reuse & Rogue-Key: reuse=20/20 recovered, rogue_forged=20/20, pop_ctrl=0/20 (0.2 ms)` |
| `challenges/c48_x25519_small_order.py` | `[OK] C48 X25519 Small-Order Torsion: 3/3 low-order points rejected (RFC 7748), valid_dh=PASS (5.2 ms)` |
| `challenges/c49_merkle_second_preimage.py` | `[OK] C49 Merkle Second-Preimage: naive_forged=1/1 PASS, rfc6962_ctrl=0/1 (0.0 ms)` |
| `challenges/c50_jwt_key_confusion.py` | `[OK] C50 JWT Key-Confusion: alg_none=forged, rs256_to_hs256=forged PASS, allowlist_ctrl=0/2 (7.2 ms)` |
| `challenges/c51_dh_mitm_vs_signed_ecdhe.py` | `[OK] C51 DH MitM vs Signed ECDHE: unauth_mitm=1/1 PASS, signed_ecdhe_ctrl=0/1 (2.8 ms)` |
| `challenges/c52_hkdf_domain_separation.py` | `[OK] C52 HKDF Domain Separation: omitted_info_collision=1/1 PASS, domain_sep_ctrl=0/1 (0.3 ms)` |
| `challenges/c53_crt_fault_native_guard.py` | `[OK] C53 Native C++20 CRT Fault Guard + OMP Batch: valid=100/100, fault_leaks=0/100, omp_1k=PASS (20.3 ms)` |
| `challenges/c54_aes_gcm_non96_iv.py` | `[OK] C54 AES-GCM Non-96-bit IV GHASH: j0_derived=PASS, strict_96bit_ctrl=0/3 (1.0 ms)` |
| `challenges/c55_textbook_rsa_homomorphism.py` | `[PASS] C55 Textbook RSA Homomorphism: 20/20 forged, rsa_pss_ctrl=0/1 PASS (179.2 ms)` |
| `challenges/c56_shamir_biased_coeff.py` | `[PASS] C56 Shamir Biased-Coeff Leak (t-1=1): 20/20 narrowed, full_field_ctrl=0/20 PASS (3.0 ms)` |
| `challenges/c57_rsa_pss_vs_pkcs1v15.py` | `[PASS] C57 RSA-PSS vs PKCS#1 v1.5: pkcs1v15_unique=1/20, rsa_pss_unique=20/20 PASS (15.1 ms)` |
| `challenges/c58_chacha20_nonce_reuse.py` | `[OK] C58 ChaCha20 Nonce-Reuse: 50/50 recovered, unique_nonce_ctrl=0/50 (3.1 ms)` |
| `challenges/c59_ct_sbox_lookup.py` | `[PASS] C59 Constant-Time C++20 S-Box: 256/256 exact, idx0_vs_idx255_ratio=1.02x PASS (8.3 ms)` |
| `challenges/c60_ed25519_context_sep.py` | `[OK] C60 Ed25519 Deterministic + Context-Sep: det_match=1/1 PASS, cross_ctx_ctrl=0/1 (1.1 ms)` |
| `challenges/c61_ct_memcmp.py` | `[OK] C61 Constant-Time C++20 memcmp: exact=PASS, byte0_vs_byte63_ratio=1.01x (13.7 ms)` |
| `challenges/c62_manger_oracle.py` | `[OK] C62 RSA-OAEP Manger >=B Oracle (512-bit): 5/5 recovered, uniform_err_ctrl=0/5 (1554.4 ms)` |
| `challenges/c63_x25519_clamping.py` | `[OK] C63 X25519 RFC 7748 Clamping: 200/200 cofactor-8 & 255-bit PASS, unclamped_violations=191/200 (0.2 ms)` |
| `challenges/c64_hybrid_x25519_mlkem.py` | `[OK] C64 Hybrid X25519+ML-KEM-768 KEM: 10/10 agreed PASS, single_comp_leak=0/10 (114.9 ms)` |
| `challenges/c65_ct_select_u64.py` | `[PASS] C65 Constant-Time C++20 select_u64: 10000/10000 exact PASS (20.9 ms)` |
| `challenges/c66_siv_nonce_misuse_resistant.py` | `[PASS] C66 Nonce-Misuse-Resistant SIV vs CTR: ctr_leaks=20/20, siv_ctrl=0/20 PASS (1.0 ms)` |
| `challenges/c67_hybrid_ed25519_mldsa.py` | `[OK] C67 Hybrid Ed25519+ML-DSA-65 Sig: 10/10 verified PASS, tamper_bypass=0/10 (890.2 ms)` |
| `challenges/c68_wiener_vs_bd_boundary.py` | `[PASS] C68 Wiener vs Boneh-Durfee Boundary: wiener(0.20)=10/10, wiener(0.27)=0/10 [C26=3/3], full_d(0.45)=0/10 PASS (51.2 ms)` |
| `challenges/c69_pollard_rho_dlog.py` | `[OK] C69 Pollard Rho DLog (q=100003): 10/10 recovered, 256-bit_ctrl=0/3 (12.5 ms)` |
| `challenges/c70_birthday_collision.py` | `[OK] C70 Birthday Collision (32-bit SHA-256): collision found in 9534 hashes PASS, full_256_ctrl=0 (10.8 ms)` |
| `challenges/c71_cbcmac_forgery.py` | `[OK] C71 CBC-MAC Variable-Length Forgery: 20/20 forged PASS, hmac_ctrl=0/20 (0.9 ms)` |
| `challenges/c72_rsa_leaked_dp.py` | `[OK] C72 RSA-CRT Leaked d_p Factoring (1024-bit): 10/10 factored, random_dp_ctrl=0/10 (110.9 ms)` |
| `challenges/c73_pollard_p_minus_1.py` | `[OK] C73 Pollard p-1 Smooth-Prime (512-bit): 5/5 factored, random_prime_ctrl=0/5 (25.8 ms)` |
| `challenges/c74_williams_p_plus_1.py` | `[OK] C74 Williams p+1 Lucas Factoring (512-bit): 3/3 factored, random_prime_ctrl=0/3 (247.9 ms)` |
| `challenges/c75_lenstra_ecm.py` | `[OK] C75 Lenstra ECM (20-bit factor in 120-bit N): 5/5 factored, prime_ctrl=0/5 (143.6 ms)` |
| `challenges/c76_ct_cswap_u64.py` | `[PASS] C76 Constant-Time C++20 cswap: 10000/10000 exact, cond0_vs_cond1_ratio=1.00x PASS (31.5 ms)` |
| `challenges/c77_suite_pca_telemetry.py` | `[PASS] C77 Suite-Wide PCA (153 rows): PC1=0.270, PC1+PC2=0.498, shuf_ctrl_PC1=0.246+/-0.011 PASS (8.7 ms)` |
| `challenges/c78_hastad_linear_scale.py` | `[OK] C78 Hastad Scaled-Message (e=3, 1024-bit): 20/20 recovered, oaep_ctrl=0/20 (154.9 ms)` |
| `challenges/c79_aes_gcm_multiblock_aad.py` | `[OK] C79 AES-GCM Multi-Block + AAD Forgery: forged_48B_aad=PASS, unique_nonce_ctrl=0/10 (0.8 ms)` |
| `challenges/c80_ct_add_sub_mod64.py` | `[PASS] C80 Constant-Time C++20 add/sub_mod64: 10000/10000 exact PASS (18.0 ms)` |
| `challenges/c81_ct_mul_inv_mod64.py` | `[PASS] C81 Constant-Time C++20 mul/inv_mod64: 5000/5000 exact PASS (13.3 ms)` |
| `challenges/c82_rsa_cross_mode_confusion.py` | `[OK] C82 RSA Cross-Mode Padding Confusion: shared_key_forged=1/1 PASS, key_sep_ctrl=0/1 (10.1 ms)` |
| `challenges/c83_elgamal_malleability_reuse.py` | `[PASS] C83 ElGamal Malleability & Nonce-Reuse: mall=20/20, reuse=20/20, unique_ctrl=0/20 PASS (0.2 ms)` |
| `challenges/c84_sha3_sponge_immunity.py` | `[PASS] C84 SHA3-256 Sponge Length-Extension Immunity: forged=0/20 PASS (0.1 ms)` |
| `challenges/c85_paillier_malleability.py` | `[PASS] C85 Paillier Additive Malleability: 20/20 forged E(m1+m2), hmac_ctrl=0/20 PASS (14.6 ms)` |
| `challenges/c86_crt_fault_vs_native.py` | `[PASS] C86 RSA-CRT Fault vs Native Guard: unguarded=100/100 factored, guarded_leaks=0/100 PASS (0.6 ms)` |
| `challenges/c87_scrypt_vs_sha256.py` | `[PASS] C87 Scrypt Memory-Hard vs SHA-256: unsalted_unique=1/20, scrypt_unique=5/5 (avg=38.4 ms) PASS (192.1 ms)` |
| `challenges/c88_ct_eq_lt_u64.py` | `[PASS] C88 Constant-Time C++20 eq/lt_u64: 10000/10000 + 36 edges exact PASS (13.5 ms)` |
| `challenges/c89_ct_zero_nonzero.py` | `[PASS] C89 Constant-Time C++20 zero/nonzero: 10000/10000 + 6 edges exact PASS (7.4 ms)` |
| `challenges/c90_rsa_e3_low_msg.py` | `[OK] C90 RSA e=3 Low-Message Cube-Root: 20/20 recovered, oaep_ctrl=0/20 (50.3 ms)` |
| `challenges/c91_forward_secrecy_ecdhe.py` | `[PASS] C91 Static DH vs Ephemeral ECDHE Forward Secrecy: static_exposed=10/10, ecdhe_ctrl=0/10 PASS (6.9 ms)` |
| `challenges/c92_chacha20_aad_tag_integrity.py` | `[PASS] C92 ChaCha20-Poly1305 AAD/Tag Integrity: valid=50/50, aad_bypass=0/50, tag_bypass=0/50 PASS (1.1 ms)` |
| `challenges/c93_ed25519_batch_verify.py` | `[OK] C93 Ed25519 Batch Verification: valid_batch=PASS, single_corrupt_caught=20/20 (21.5 ms)` |
| `challenges/c94_hkdf_entropy_extract.py` | `[PASS] C94 HKDF Entropy Extraction: 100/100 unique PRKs, mean_byte=130.7/255 PASS (0.6 ms)` |
| `challenges/c95_ct_memzero.py` | `[OK] c95_ct_memzero: nonzero_before=64/64, nonzero_after=0/64, sizes_wiped=256/256` |
| `challenges/c96_aes_gcm_tag_truncation.py` | `[OK] c96_aes_gcm_tag_truncation: 8bit_forged=1/1 (attempts=121), 128bit_forged=0/256, orig_tag_len=16B` |
| `challenges/c97_sig_size_speed_bench.py` | `[OK] c97_sig_size_speed_bench: RSA1024=128B (0.43ms/50v), P256=70B (2.38ms/50v), Ed25519=64B (10.58ms/50v)` |
| `challenges/c98_dh_generator_validation.py` | `[OK] c98_dh_generator_validation: collapse=1/1 (s1=1, spm1_in_order2=True), bad_rejected=4/4, good_accepted=1/1` |
| `challenges/c99_lamport_ots_reuse.py` | `[OK] c99_lamport_ots_reuse: verify=2/2, both_preimages_leaked=115/256 (44.9%), ots_reuse_blocked=1/1` |
| `challenges/c100_milestone_integrity.py` | `[PASS] c100_milestone_integrity: challenge_files=130 (py=127, sage=3), missing_docstrings=0, missing_runner=0, version_sync=True (3.5.0), results_rows=153, fails=0, skips=0 PASS` |
| `challenges/c101_wots_checksum_forgery.py` | `[OK] c101_wots_checksum_forgery: no_csum_forged=20/20, with_csum_forged=0/20` |
| `challenges/c102_hpke_context_binding.py` | `[OK] c102_hpke_context_binding: unbound_replay=10/10, bound_valid=10/10, bound_replay=0/10` |
| `challenges/c103_ct_memcpy_if.py` | `[PASS] c103_ct_memcpy_if: exact=1000/1000, cond0_vs_cond1_ratio=1.13x PASS` |
| `challenges/c104_hmac_short_key_bruteforce.py` | `[OK] c104_hmac_short_key_bruteforce: weak16_recovered=1/1 (attempts=5252), strong256_hits=0/256` |
| `challenges/c105_pbkdf2_salt_reuse.py` | `[OK] c105_pbkdf2_salt_reuse: fixed_salt_unique=1/20, random_salt_unique=20/20` |
| `challenges/c106_merkle_inclusion_proof.py` | `[OK] c106_merkle_inclusion_proof: valid=16/16, tampered_sib_bypass=0/16, wrong_leaf_bypass=0/16` |
| `challenges/c107_aead_key_commitment.py` | `[OK] c107_aead_key_commitment: valid=20/20, wrong_key_bypass=0/20` |
| `challenges/c108_ct_cswap_bytes.py` | `[PASS] c108_ct_cswap_bytes: exact=1000/1000, cond0_vs_cond1_ratio=0.94x PASS` |
| `challenges/c109_ecdsa_rfc6979_determinism.py` | `[OK] c109_ecdsa_rfc6979_determinism: repeat_match=20/20, distinct_msgs_unique_k=20/20` |
| `challenges/c110_shamir_share_refresh.py` | `[OK] c110_shamir_share_refresh: refreshed_ok=20/20, mixed_epoch_leak=0/20` |
| `challenges/c111_rsa_pss_salt_length.py` | `[OK] c111_rsa_pss_salt_length: salt0_unique=1/20, max_salt_unique=20/20` |
| `challenges/c112_hkdf_expand_limit.py` | `[OK] c112_hkdf_expand_limit: max_8160B_ok=1/1, over_8161B_rejected=1/1` |
| `challenges/c113_aes_gcm_zero_iv_leak.py` | `[OK] c113_aes_gcm_zero_iv_leak: zero_iv_unique=1/20, random_iv_unique=20/20` |
| `challenges/c114_ct_minmax_u64.py` | `[PASS] c114_ct_minmax_u64: random=10000/10000, edges=36/36 PASS` |
| `challenges/c115_ed25519_canonical_s_check.py` | `[OK] c115_ed25519_canonical_s_check: valid=20/20, malleated_s_plus_L_accepted=0/20` |
| `challenges/c116_rsa_oaep_label_binding.py` | `[OK] c116_rsa_oaep_label_binding: valid=20/20, wrong_label_bypass=0/40` |
| `challenges/c117_hmac_truncation_forgery.py` | `[OK] c117_hmac_truncation_forgery: 8bit_forged=1/1 (attempts=181), 512bit_forged=0/256` |
| `challenges/c118_p256_offcurve_point_rejection.py` | `[OK] c118_p256_offcurve_point_rejection: valid=20/20, offcurve_rejected=20/20` |
| `challenges/c119_aes_gmac_aad_only.py` | `[OK] c119_aes_gmac_aad_only: valid=20/20, aad_tamper_bypass=0/20` |
| `challenges/c120_ct_rotate_u64.py` | `[PASS] c120_ct_rotate_u64: random=10000/10000, edges=40/40 PASS` |
| `challenges/c121_x448_key_agreement.py` | `[OK] c121_x448_key_agreement: matched=20/20 (56B), wrong_peer_match=0/20` |
| `challenges/c122_ed448_sign_verify.py` | `[OK] c122_ed448_sign_verify: valid=20/20 (114B), msg_tamper_bypass=0/20, sig_tamper_bypass=0/20` |
| `challenges/c123_aes_key_wrap_rfc3394.py` | `[OK] c123_aes_key_wrap_rfc3394: valid=20/20 (40B), tamper_bypass=0/20` |
| `challenges/c124_poly1305_mac_standalone.py` | `[OK] c124_poly1305_mac_standalone: valid=20/20 (16B), msg_tamper_bypass=0/20, tag_tamper_bypass=0/20` |
| `challenges/c125_aes_key_wrap_with_padding.py` | `[OK] c125_aes_key_wrap_with_padding: valid=20/20, tamper_bypass=0/20` |
| `challenges/c126_ct_bswap_popcount64.py` | `[PASS] c126_ct_bswap_popcount64: random=10000/10000, edges=7/7 PASS` |
| `challenges/c127_blake2b_keyed_mac.py` | `[OK] c127_blake2b_keyed_mac: valid=20/20, cross_person_eq=0/20, tamper_bypass=0/20` |
| `challenges/c128_shake256_xof_domain_sep.py` | `[OK] c128_shake256_xof_domain_sep: raw_prefix_collision=20/20, domain_sep_collision=0/20` |
| `challenges/c129_aes_ccm_aead.py` | `[OK] c129_aes_ccm_aead: valid=20/20, aad_bypass=0/20, ct_bypass=0/20` |
| `challenges/c130_hkdf_expand_equivalence.py` | `[OK] c130_hkdf_expand_equivalence: exact_match=20/20, diff_salt_collision=0/20` |
