# Proper Challenges Results

Generated automatically by `challenges/run_all.py` at `5737086` (2026-12-09 20:11 UTC).

| Script | Observed Output |
| :--- | :--- |
| `challenges/c1_c2a_verify.py` | `[OK] C1: RSA-896 (896 bits, verify published factorisation): PASS (85.72 ms)` |
| `challenges/c1_c2a_verify.py` | `[OK] C2A: RSA-250 (829 bits, verify published factorisation): PASS (26.55 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[OK] C2B 35-bit (11 digits): 17183539171 -> 131101 x 131071 (0.24 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[OK] C2B 48-bit (15 digits): 281475647799167 -> 16777259 x 16777213 (0.55 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[OK] C2B 60-bit (19 digits): 1152921470247108503 -> 1073741827 x 1073741789 (22.09 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[OK] C2B 128-bit control (bounded budget=2000): factored=0/1 PASS` |
| `challenges/c3_batch_gcd.py` | `[OK] C3 Batch GCD (N=64, K=4, 256-bit): found=4/4 planted (gcd=1.0 ms, gen=0.0 ms)` |
| `challenges/c3_batch_gcd.py` | `[OK] C3 Batch GCD unplanted control (N=16, K=0, 64-bit): false_positives=0/16 PASS` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.20): 20/20 recovered (7.7 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.25): 9/20 recovered (25.9 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.28): 0/20 recovered (37.0 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.30): 0/20 recovered (42.8 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.33): 0/20 recovered (59.2 ms)` |
| `challenges/c4_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.40): 0/20 recovered (64.0 ms)` |
| `challenges/c5_hnp_fpylll_grid.py` | `[SKIP] C5 HNP Grid: skipped (fpylll not installed)` |
| `challenges/c6_ecdsa_nonce_reuse.py` | `[OK] C6 P-256: recovered=1000/1000, neg_ctrl=0/1000 (1011.7 ms)` |
| `challenges/c6_ecdsa_nonce_reuse.py` | `[OK] C6 P-384: recovered=1000/1000, neg_ctrl=0/1000 (8841.7 ms)` |
| `challenges/c7_coppersmith.sage` | `[FAIL] TIMEOUT (>60s)` |
| `challenges/c8_hastad_broadcast.py` | `[OK] C8 Hastad (e=3, 2048-bit): unpadded=200/200, oaep_ctrl=0/200 (21028.9 ms)` |
| `challenges/c9_crt_fault.py` | `[OK] C9 Bellcore CRT Fault (2048-bit): recovered=1000/1000, guarded_ctrl=0/1000 (24293.7 ms)` |
| `challenges/c10_bleichenbacher.py` | `[OK] C10 Bleichenbacher (256-bit): 1/1 recovered, implicit_reject_ctrl=0/1 | queries median=38100, max=38100 (16613.7 ms)` |
| `challenges/c11_ascad_pca.py` | `[OK] C11 ASCAD 1st-Order CPA (2000 traces, byte=2): key_rank=97/256` |
| `challenges/c11_ascad_pca.py` | `[OK] C11 ASCAD PCA-Template (50x2000 subsets): median_rank=186.0/256, shuffled_ctrl=144.5/256` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor Sim (N=15, a=7): 7/20 runs factored (320.0 ms)` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor Sim (N=21, a=2): 6/20 runs factored (184.0 ms)` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor Sim (N=35, a=2): 7/20 runs factored (107.4 ms)` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor Sim prime control (N=17, a=3): 0/20 factored PASS` |
| `challenges/c12_shor_and_resources.py` | `[OK] C12 Shor State-Vector QFT (N=143, Q=1024): factored 11 x 13 (10.3 ms)` |
| `challenges/c12_shor_and_resources.py` | `[OK] RSA-2048 Resource Estimate (Gidney & Ekerå, Quantum 5, 433, 2021): ~20M noisy qubits, ~8 hours.` |
| `challenges/c13_pqc_acvp.py` | `[OK] C13 Lean 4 (LatticeCryptoDefs.lean): verified (1341.4 ms)` |
| `challenges/c13_pqc_acvp.py` | `[SKIP] C13 PQC ACVP: skipped (kyber-py / dilithium-py not installed)` |
| `challenges/c14_common_modulus.py` | `[OK] C14 RSA Common Modulus (2048-bit, e1=65537, e2=17): 200/200 recovered, diffmod_ctrl=0/200 (701.3 ms)` |
| `challenges/c15_pohlig_hellman.py` | `[OK] C15 Pohlig-Hellman (57-bit smooth p): 50/50 recovered, safeprime_ctrl=0/50 (41.9 ms)` |
| `challenges/c16_invalid_curve_ecdh.py` | `[OK] C16 Invalid-Curve ECDH (5 primes, 15-bit): 10/10 recovered, valid_ctrl=0/10 (5.9 ms)` |
| `challenges/c17_aes_gcm_nonce_reuse.py` | `[OK] C17 AES-GCM Nonce-Reuse: recovered GHASH H & forged valid tag, unique_nonce_ctrl=0/10 (28.6 ms)` |
| `challenges/c18_cbc_padding_oracle.py` | `[OK] C18 AES-CBC Padding Oracle: 10/10 recovered, etm_ctrl=0/10 (1056.8 ms)` |
| `challenges/c19_fermat_close_primes.py` | `[OK] C19 Fermat Close-Prime (2048-bit): 3/3 factored, random_ctrl=0/3 (2996.5 ms)` |
| `challenges/c20_franklin_reiter.py` | `[OK] C20 Franklin-Reiter (2048-bit, e=3): 50/50 recovered, unrelated_ctrl=0/50 (291.8 ms)` |
| `challenges/c21_mt19937_clone.py` | `[OK] C21 MT19937 State Clone: 100/100 future 32-bit outputs predicted, csprng_ctrl=0/100 (11.60 ms)` |
| `challenges/c22_hash_length_extension.py` | `[OK] C22 SHA-256 Length-Extension: 20/20 forged, hmac_ctrl=0/20 (17.25 ms)` |
| `challenges/c23_e3_sig_forgery.py` | `[OK] C23 e=3 Sig Forgery (2048-bit): lax=20/20, strict_ctrl=0/20 (320.5 ms)` |
| `challenges/c24_lwe_bkz_ladder.py` | `[SKIP] C24 LWE BKZ Ladder: skipped (fpylll not installed)` |
| `challenges/c25_sha1_space_probes.py` | `[OK] C25 Space Probes: diff(1r=2.9/32, 80r=80.4/160) | ANF deg(1r=6, 4r=8/8) | Grover(N=1024)=25 iters, p=0.999, ctrl_p=0.0010 (193.9 ms)` |
| `challenges/c26_boneh_durfee.sage` | `[FAIL] TIMEOUT (>60s)` |
| `challenges/c27_kocher_timing.py` | `[OK] C27 Kocher Timing (521-bit modexp): hw=1=675 ns vs hw=16=39619 ns (ratio=31.62x), 12/16 bits recovered, ct_kernel_ratio=1.06x` |
| `challenges/c28_ecdsa_lcg_nonces.py` | `[SKIP] C28 ECDSA LCG Nonces: skipped (fpylll not installed)` |
| `challenges/c29_cayley_tensor_qubit.py` | `[OK] C29 Cayley Tensor-Cell Qubit (12q, numpy-cpu): unitary_err=6.7e-16, grover_p=0.9999, quant_err=9.4e-04, symp_err=0.0e+00, e8=240, leech=196560, q8_drift=3.80/64, clifford_ghz=64q (28.8 ms)` |
| `challenges/c30_babai_cvp.py` | `[SKIP] C30 Babai Nearest Plane CVP: skipped (fpylll not installed)` |
| `challenges/c31_lwe_babai_cvp.py` | `[SKIP] C31 LWE-to-CVP Babai: skipped (fpylll not installed)` |
| `challenges/c32_bleichenbacher_fft_ecdsa.py` | `[OK] C32 Bleichenbacher Fourier ECDSA (P-256, 2-bit bias, m=200): 8-bit key suffix recovered (peak=0.9030), csprng_ctrl=0.0691 PASS (4532.8 ms)` |
| `challenges/c33_coppersmith_stereotyped.sage` | `[OK] C33 Coppersmith Stereotyped (1024-bit, e=3): 64-bit=5/5 recovered, 512-bit_ctrl=0/5 (18071.9 ms)` |
| `challenges/c34_rsa_lsb_oracle.py` | `[OK] C34 RSA LSB Parity Oracle (1024-bit): 2/2 recovered, oaep_ctrl=0/2 (22776.0 ms)` |
| `challenges/c35_cbc_bitflip.py` | `[OK] C35 AES-CBC Bit-Flipping: 20/20 forged, aesgcm_ctrl=0/20 (13.0 ms)` |
| `challenges/c36_ecdsa_malleability.py` | `[OK] C36 ECDSA Malleability (P-256): 20/20 malleated-valid, low_s_ctrl=0/20 (56.2 ms)` |
| `challenges/c37_hastad_e5.py` | `[OK] C37 Hastad Broadcast (e=5, 1024-bit): 20/20 recovered, oaep_ctrl=0/20 (3178.2 ms)` |
| `challenges/c38_dh_small_subgroup.py` | `[OK] C38 DH Small-Subgroup Confinement: 20/20 recovered, safe_order_ctrl=0/20 (0.9 ms)` |
| `challenges/c39_aes_ctr_nonce_reuse.py` | `[OK] C39 AES-CTR Nonce-Reuse: 50/50 recovered, unique_nonce_ctrl=0/50 (1.9 ms)` |
| `challenges/c40_weak_kdf_vs_pbkdf2.py` | `[OK] C40 Weak KDF vs PBKDF2: SHA-256 10k crack=6.8 ms, PBKDF2(100k) 1-guess=44.8 ms (est 10k=448s) PASS (51.6 ms)` |
| `challenges/c41_weak_prng_rsa.py` | `[OK] C41 Weak-PRNG RSA Shared-Prime: 10/10 factored, urandom_ctrl=0/10 (403.2 ms)` |
| `challenges/c42_aes_ecb_distinguisher.py` | `[OK] C42 AES-ECB IND-CPA Distinguisher: 50/50 distinguished, cbc_ctrl=0/50 PASS (13.3 ms)` |
| `challenges/c43_hmac_timing.py` | `[OK] C43 HMAC Timing Side-Channel: naive_eq ratio=4.34x, compare_digest_ctrl=1.00x PASS (81.7 ms)` |
| `challenges/c44_shamir_feldman_vss.py` | `[OK] C44 Shamir Secret Sharing + Feldman VSS (3-of-5): 20/20 recovered, forged_vss_rejected=20/20 (0.3 ms)` |
| `challenges/c45_chacha20_poly1305_nonce_reuse.py` | `[OK] C45 ChaCha20-Poly1305 Nonce-Reuse: recovered (r, s) & forged valid tag PASS, unique_nonce_ctrl=0/10 (1.1 ms)` |
| `challenges/c46_rsa_blinding.py` | `[OK] C46 RSA Blinding Mitigation (1024-bit): 50/50 exact unblind, unique_internal_inputs=50/50 PASS (793.1 ms)` |
| `challenges/c47_schnorr_rogue_key.py` | `[OK] C47 Schnorr Nonce-Reuse & Rogue-Key: reuse=20/20 recovered, rogue_forged=20/20, pop_ctrl=0/20 (0.2 ms)` |
| `challenges/c48_x25519_small_order.py` | `[OK] C48 X25519 Small-Order Torsion: 3/3 low-order points rejected (RFC 7748), valid_dh=PASS (55.1 ms)` |
| `challenges/c49_merkle_second_preimage.py` | `[OK] C49 Merkle Second-Preimage: naive_forged=1/1 PASS, rfc6962_ctrl=0/1 (0.0 ms)` |
| `challenges/c50_jwt_key_confusion.py` | `[OK] C50 JWT Key-Confusion: alg_none=forged, rs256_to_hs256=forged PASS, allowlist_ctrl=0/2 (36.2 ms)` |
| `challenges/c51_dh_mitm_vs_signed_ecdhe.py` | `[OK] C51 DH MitM vs Signed ECDHE: unauth_mitm=1/1 PASS, signed_ecdhe_ctrl=0/1 (8.7 ms)` |
| `challenges/c52_hkdf_domain_separation.py` | `[OK] C52 HKDF Domain Separation: omitted_info_collision=1/1 PASS, domain_sep_ctrl=0/1 (1.1 ms)` |
| `challenges/c53_crt_fault_native_guard.py` | `[OK] C53 Native C++20 CRT Fault Guard + OMP Batch: valid=100/100, fault_leaks=0/100, omp_1k=PASS (42.8 ms)` |
| `challenges/c54_aes_gcm_non96_iv.py` | `[OK] C54 AES-GCM Non-96-bit IV GHASH: j0_derived=PASS, strict_96bit_ctrl=0/3 (1.1 ms)` |
| `challenges/c55_textbook_rsa_homomorphism.py` | `[OK] C55 Textbook RSA Homomorphism: 20/20 forged, rsa_pss_ctrl=0/1 PASS (510.0 ms)` |
| `challenges/c56_shamir_biased_coeff.py` | `[OK] C56 Shamir Biased-Coeff Leak (t-1=1): 20/20 narrowed, full_field_ctrl=0/20 PASS (4.9 ms)` |
| `challenges/c57_rsa_pss_vs_pkcs1v15.py` | `[OK] C57 RSA-PSS vs PKCS#1 v1.5: pkcs1v15_unique=1/20, rsa_pss_unique=20/20 PASS (103.2 ms)` |
| `challenges/c58_chacha20_nonce_reuse.py` | `[OK] C58 ChaCha20 Nonce-Reuse: 50/50 recovered, unique_nonce_ctrl=0/50 (13.4 ms)` |
| `challenges/c59_ct_sbox_lookup.py` | `[OK] C59 Constant-Time C++20 S-Box: 256/256 exact, idx0_vs_idx255_ratio=1.01x PASS (9.6 ms)` |
| `challenges/c60_ed25519_context_sep.py` | `[OK] C60 Ed25519 Deterministic + Context-Sep: det_match=1/1 PASS, cross_ctx_ctrl=0/1 (9.3 ms)` |
| `challenges/c61_ct_memcmp.py` | `[OK] C61 Constant-Time C++20 memcmp (seed=deterministic): exact=PASS, ct_ratio=1.01x, leaky_ctrl_ratio=3.60x PASS (28.7 ms)` |
| `challenges/c62_manger_oracle.py` | `[OK] C62 RSA-OAEP Manger >=B Oracle (512-bit): 5/5 recovered, uniform_err_ctrl=0/5 (5268.4 ms)` |
| `challenges/c63_x25519_clamping.py` | `[OK] C63 X25519 RFC 7748 Clamping: 200/200 cofactor-8 & 255-bit PASS, unclamped_violations=191/200 (3.1 ms)` |
| `challenges/c64_hybrid_x25519_mlkem.py` | `[SKIP] C64 Hybrid X25519+ML-KEM-768: skipped (kyber-py not installed)` |
| `challenges/c65_ct_select_u64.py` | `[OK] C65 Constant-Time C++20 select_u64: 10000/10000 exact PASS (51.4 ms)` |
| `challenges/c66_siv_nonce_misuse_resistant.py` | `[OK] C66 Nonce-Misuse-Resistant SIV vs CTR: ctr_leaks=20/20, siv_ctrl=0/20 PASS (1.6 ms)` |
| `challenges/c67_hybrid_ed25519_mldsa.py` | `[SKIP] C67 Hybrid Ed25519+ML-DSA-65: skipped (dilithium-py not installed)` |
| `challenges/c68_wiener_vs_bd_boundary.py` | `[OK] C68 Wiener vs Boneh-Durfee Boundary: wiener(0.20)=10/10, wiener(0.27)=0/10 [C26=3/3], full_d(0.45)=0/10 PASS (513.3 ms)` |
| `challenges/c69_pollard_rho_dlog.py` | `[OK] C69 Pollard Rho DLog (q=100003): 10/10 recovered, 256-bit_ctrl=0/3 (21.8 ms)` |
| `challenges/c70_birthday_collision.py` | `[OK] C70 Birthday Collision (32-bit SHA-256): collision found in 9534 hashes PASS, full_256_ctrl=0 (7.8 ms)` |
| `challenges/c71_cbcmac_forgery.py` | `[OK] C71 CBC-MAC Variable-Length Forgery: 20/20 forged PASS, hmac_ctrl=0/20 (2.4 ms)` |
| `challenges/c72_rsa_leaked_dp.py` | `[OK] C72 RSA-CRT Leaked d_p Factoring (1024-bit): 10/10 factored, random_dp_ctrl=0/10 (322.0 ms)` |
| `challenges/c73_pollard_p_minus_1.py` | `[OK] C73 Pollard p-1 Smooth-Prime (512-bit): 5/5 factored, random_prime_ctrl=0/5 (262.3 ms)` |
| `challenges/c74_williams_p_plus_1.py` | `[OK] C74 Williams p+1 Lucas Factoring (512-bit): 3/3 factored, random_prime_ctrl=0/3 (870.2 ms)` |
| `challenges/c75_lenstra_ecm.py` | `[OK] C75 Lenstra ECM (20-bit factor in 120-bit N): 5/5 factored, prime_ctrl=0/5 (1130.9 ms)` |
| `challenges/c76_ct_cswap_u64.py` | `[OK] C76 Constant-Time C++20 cswap: 10000/10000 exact, timing_smoke_ratio=1.04x PASS (29.3 ms)` |
| `challenges/c77_suite_pca_telemetry.py` | `[OK] C77 Suite-Wide PCA (1005 rows): PC1=0.354, PC1+PC2=0.550, shuf_ctrl_PC1=0.185+/-0.006 PASS (109.3 ms)` |
| `challenges/c78_hastad_linear_scale.py` | `[OK] C78 Hastad Scaled-Message (e=3, 1024-bit): 20/20 recovered, oaep_ctrl=0/20 (707.8 ms)` |
| `challenges/c79_aes_gcm_multiblock_aad.py` | `[OK] C79 AES-GCM Multi-Block + AAD Forgery: forged_48B_aad=PASS, unique_nonce_ctrl=0/10 (4.2 ms)` |
| `challenges/c80_ct_add_sub_mod64.py` | `[OK] C80 Constant-Time C++20 add/sub_mod64: 10000/10000 exact PASS (82.7 ms)` |
| `challenges/c81_ct_mul_inv_mod64.py` | `[OK] C81 Constant-Time C++20 mul/inv_mod64: 5000/5000 exact PASS (66.4 ms)` |
| `challenges/c82_rsa_cross_mode_confusion.py` | `[OK] C82 RSA Cross-Mode Padding Confusion: shared_key_forged=1/1 PASS, key_sep_ctrl=0/1 (46.8 ms)` |
| `challenges/c83_elgamal_malleability_reuse.py` | `[OK] C83 ElGamal Malleability & Nonce-Reuse: mall=20/20, reuse=20/20, unique_ctrl=0/20 PASS (0.2 ms)` |
| `challenges/c84_sha3_sponge_immunity.py` | `[OK] C84 SHA3-256 Sponge Length-Extension Immunity: forged=0/20 PASS (0.1 ms)` |
| `challenges/c85_paillier_malleability.py` | `[OK] C85 Paillier Additive Malleability: 20/20 forged E(m1+m2), hmac_ctrl=0/20 PASS (74.1 ms)` |
| `challenges/c86_crt_fault_vs_native.py` | `[OK] C86 RSA-CRT Fault vs Native Guard: unguarded=100/100 factored, guarded_leaks=0/100 PASS (2.4 ms)` |
| `challenges/c87_scrypt_vs_sha256.py` | `[OK] C87 Scrypt Memory-Hard vs SHA-256: unsalted_unique=1/20, scrypt_unique=5/5 (avg=89.4 ms) PASS (447.2 ms)` |
| `challenges/c88_ct_eq_lt_u64.py` | `[OK] C88 Constant-Time C++20 eq/lt_u64: 10000/10000 + 36 edges exact PASS (31.2 ms)` |
| `challenges/c89_ct_zero_nonzero.py` | `[OK] C89 Constant-Time C++20 zero/nonzero: 10000/10000 + 6 edges exact PASS (10.3 ms)` |
| `challenges/c90_rsa_e3_low_msg.py` | `[OK] C90 RSA e=3 Low-Message Cube-Root: 20/20 recovered, oaep_ctrl=0/20 (265.9 ms)` |
| `challenges/c91_forward_secrecy_ecdhe.py` | `[OK] C91 Static DH vs Ephemeral ECDHE Forward Secrecy: static_exposed=10/10, ecdhe_ctrl=0/10 PASS (45.0 ms)` |
| `challenges/c92_chacha20_aad_tag_integrity.py` | `[OK] C92 ChaCha20-Poly1305 AAD/Tag Integrity: valid=50/50, aad_bypass=0/50, tag_bypass=0/50 PASS (1.2 ms)` |
| `challenges/c93_ed25519_batch_verify.py` | `[OK] C93 Ed25519 Batch Verification: valid_batch=PASS, single_corrupt_caught=20/20 (106.0 ms)` |
| `challenges/c94_hkdf_entropy_extract.py` | `[OK] C94 HKDF Entropy Extraction: 100/100 unique PRKs, mean_byte=126.5/255 PASS (1.0 ms)` |
| `challenges/c95_ct_memzero.py` | `[OK] c95_ct_memzero: nonzero_before=63/64, nonzero_after=0/64, sizes_wiped=256/256` |
| `challenges/c96_aes_gcm_tag_truncation.py` | `[OK] c96_aes_gcm_tag_truncation: 8bit_forged=1/1 (attempts=86), 128bit_forged=0/256, orig_tag_len=16B` |
| `challenges/c97_sig_size_speed_bench.py` | `[OK] c97_sig_size_speed_bench: RSA1024=128B (0.69ms/50v), P256=70B (11.86ms/50v), Ed25519=64B (19.38ms/50v)` |
| `challenges/c98_dh_generator_validation.py` | `[OK] c98_dh_generator_validation: collapse=1/1 (s1=1, spm1_in_order2=True), bad_rejected=4/4, good_accepted=1/1` |
| `challenges/c99_lamport_ots_reuse.py` | `[OK] c99_lamport_ots_reuse: verify=2/2, both_preimages_leaked=115/256 (44.9%), ots_reuse_blocked=1/1` |
| `challenges/c100_milestone_integrity.py` | `[FAIL] AssertionError: unexpected fails=5 or skips=8` |
| `challenges/c101_wots_checksum_forgery.py` | `[OK] c101_wots_checksum_forgery: no_csum_forged=20/20, with_csum_forged=0/20` |
| `challenges/c102_hpke_context_binding.py` | `[OK] c102_hpke_context_binding: unbound_replay=10/10, bound_valid=10/10, bound_replay=0/10` |
| `challenges/c103_ct_memcpy_if.py` | `[OK] c103_ct_memcpy_if: exact=1000/1000, timing_smoke_ratio=0.99x PASS` |
| `challenges/c104_hmac_short_key_bruteforce.py` | `[OK] c104_hmac_short_key_bruteforce: weak16_recovered=1/1 (attempts=38538), strong256_hits=0/256` |
| `challenges/c105_pbkdf2_salt_reuse.py` | `[OK] c105_pbkdf2_salt_reuse: fixed_salt_unique=1/20, random_salt_unique=20/20` |
| `challenges/c106_merkle_inclusion_proof.py` | `[OK] c106_merkle_inclusion_proof: valid=16/16, tampered_sib_bypass=0/16, wrong_leaf_bypass=0/16` |
| `challenges/c107_aead_key_commitment.py` | `[OK] c107_aead_key_commitment: valid=20/20, wrong_key_bypass=0/20` |
| `challenges/c108_ct_cswap_bytes.py` | `[OK] c108_ct_cswap_bytes: exact=1000/1000, timing_smoke_ratio=0.85x PASS` |
| `challenges/c109_ecdsa_rfc6979_determinism.py` | `[OK] c109_ecdsa_rfc6979_determinism: repeat_match=20/20, distinct_msgs_unique_k=20/20` |
| `challenges/c110_shamir_share_refresh.py` | `[OK] c110_shamir_share_refresh: refreshed_ok=20/20, mixed_epoch_leak=0/20` |
| `challenges/c111_rsa_pss_salt_length.py` | `[OK] c111_rsa_pss_salt_length: salt0_unique=1/20, max_salt_unique=20/20` |
| `challenges/c112_hkdf_expand_limit.py` | `[OK] c112_hkdf_expand_limit: max_8160B_ok=1/1, over_8161B_rejected=1/1` |
| `challenges/c113_aes_gcm_zero_iv_leak.py` | `[OK] c113_aes_gcm_zero_iv_leak: zero_iv_unique=1/20, random_iv_unique=20/20` |
| `challenges/c114_ct_minmax_u64.py` | `[OK] c114_ct_minmax_u64: random=10000/10000, edges=36/36 PASS` |
| `challenges/c115_ed25519_canonical_s_check.py` | `[OK] c115_ed25519_canonical_s_check: valid=20/20, malleated_s_plus_L_accepted=0/20` |
| `challenges/c116_rsa_oaep_label_binding.py` | `[OK] c116_rsa_oaep_label_binding: valid=20/20, wrong_label_bypass=0/40` |
| `challenges/c117_hmac_truncation_forgery.py` | `[OK] c117_hmac_truncation_forgery: 8bit_forged=1/1 (attempts=81), 512bit_forged=0/256` |
| `challenges/c118_p256_offcurve_point_rejection.py` | `[OK] c118_p256_offcurve_point_rejection: valid=20/20, offcurve_rejected=20/20` |
| `challenges/c119_aes_gmac_aad_only.py` | `[OK] c119_aes_gmac_aad_only: valid=20/20, aad_tamper_bypass=0/20` |
| `challenges/c120_ct_rotate_u64.py` | `[OK] c120_ct_rotate_u64: random=10000/10000, edges=40/40 PASS` |
| `challenges/c121_x448_key_agreement.py` | `[OK] c121_x448_key_agreement: matched=20/20 (56B), wrong_peer_match=0/20` |
| `challenges/c122_ed448_sign_verify.py` | `[OK] c122_ed448_sign_verify: valid=20/20 (114B), msg_tamper_bypass=0/20, sig_tamper_bypass=0/20` |
| `challenges/c123_aes_key_wrap_rfc3394.py` | `[OK] c123_aes_key_wrap_rfc3394: valid=20/20 (40B), tamper_bypass=0/20` |
| `challenges/c124_poly1305_mac_standalone.py` | `[OK] c124_poly1305_mac_standalone: valid=20/20 (16B), msg_tamper_bypass=0/20, tag_tamper_bypass=0/20` |
| `challenges/c125_aes_key_wrap_with_padding.py` | `[OK] c125_aes_key_wrap_with_padding: valid=20/20, tamper_bypass=0/20` |
| `challenges/c126_ct_bswap_popcount64.py` | `[OK] c126_ct_bswap_popcount64: random=10000/10000, edges=7/7 PASS` |
| `challenges/c127_blake2b_keyed_mac.py` | `[OK] c127_blake2b_keyed_mac: valid=20/20, cross_person_eq=0/20, tamper_bypass=0/20` |
| `challenges/c128_shake256_xof_domain_sep.py` | `[OK] c128_shake256_xof_domain_sep: raw_prefix_collision=20/20, domain_sep_collision=0/20` |
| `challenges/c129_aes_ccm_aead.py` | `[OK] c129_aes_ccm_aead: valid=20/20, aad_bypass=0/20, ct_bypass=0/20` |
| `challenges/c130_hkdf_expand_equivalence.py` | `[OK] c130_hkdf_expand_equivalence: exact_match=20/20, diff_salt_collision=0/20` |
| `challenges/c131_aes_gcmsiv_nonce_misuse.py` | `[OK] c131_aes_gcmsiv_nonce_misuse: distinct_cts=20/20, valid=20/20, tamper_bypass=0/20` |
| `challenges/c132_scrypt_cost_scaling.py` | `[OK] c132_scrypt_cost_scaling: n4096=22.5ms, n16384=72.8ms (ratio=3.24x), deterministic=1/1` |
| `challenges/c133_ct_clz_ctz64.py` | `[OK] c133_ct_clz_ctz64: random=10000/10000, edges=66/66 PASS` |
| `challenges/c134_ecdsa_secp256k1_low_s.py` | `[OK] c134_ecdsa_secp256k1_low_s: valid=20/20, tamper_bypass=0/20, low_s_valid=20/20` |
| `challenges/c135_sha512_256_distinct_iv.py` | `[OK] c135_sha512_256_distinct_iv: distinct_from_trunc_sha512=20/20` |
| `challenges/c136_x509_ed25519_cert_verify.py` | `[OK] c136_x509_ed25519_cert_verify: valid=10/10, tbs_tamper_bypass=0/10` |
| `challenges/c137_aes_ocb3_aead.py` | `[OK] c137_aes_ocb3_aead: valid=20/20, aad_bypass=0/20, ct_bypass=0/20` |
| `challenges/c138_x509_ca_chain_verify.py` | `[OK] c138_x509_ca_chain_verify: valid_leaf=10/10, rogue_ca_accepted=0/10` |
| `challenges/c139_ct_absdiff_satsub_u64.py` | `[OK] c139_ct_absdiff_satsub_u64: random=10000/10000, edges=36/36 PASS` |
| `challenges/c140_hkdf_sha512_ceiling.py` | `[OK] c140_hkdf_sha512_ceiling: distinct_from_sha256=20/20, max_16320B_ok=1/1, over_16321B_rejected=1/1` |
| `challenges/c141_rsa_oaep_ind_cpa.py` | `[OK] c141_rsa_oaep_ind_cpa: unique_cts=20/20, tamper_bypass=0/20` |
| `challenges/c142_hmac_sha3_256_integrity.py` | `[OK] c142_hmac_sha3_256_integrity: valid=20/20 (32B), msg_bypass=0/20, tag_bypass=0/20` |
| `challenges/c143_aes_ecb_byte_at_a_time.py` | `[OK] c143_aes_ecb_byte_at_a_time: ecb_recovered=10/10, cbc_rand_iv_ctrl=0/10` |
| `challenges/c144_aes_cbc_iv_equals_key.py` | `[OK] c144_aes_cbc_iv_equals_key: key_recovered=20/20, rand_iv_ctrl=0/20` |
| `challenges/c145_ecdsa_related_nonce_offset.py` | `[OK] c145_ecdsa_related_nonce_offset: recovered=20/20, csprng_ctrl=0/20` |
| `challenges/c146_rsa_blind_sig_forgery.py` | `[OK] c146_rsa_blind_sig_forgery: textbook_forged=20/20, rsa_pss_ctrl=0/20` |
| `challenges/c147_rc4_second_byte_bias.py` | `[OK] c147_rc4_second_byte_bias: rc4_recovered=5/5 (samples=20000), chacha20_ctrl=0/5` |
| `challenges/c148_truncated_lcg_crack.py` | `[OK] c148_truncated_lcg_crack: lcg48_cracked=10/10, csprng_ctrl=0/10` |
| `challenges/c149_aes_ecb_cut_and_paste.py` | `[OK] c149_aes_ecb_cut_and_paste: ecb_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c150_aes_ctr_bitflip_privilege.py` | `[OK] c150_aes_ctr_bitflip_privilege: ctr_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c151_repeating_key_xor_crack.py` | `[OK] c151_repeating_key_xor_crack: xor_recovered=10/10, chacha20_ctrl=0/10` |
| `challenges/c152_rsa_leaked_d_factoring.py` | `[OK] c152_rsa_leaked_d_factoring: factored=20/20 (1024-bit), wrong_d_ctrl=0/20` |
| `challenges/c153_xorshift32_state_inversion.py` | `[OK] c153_xorshift32_state_inversion: cracked=20/20, csprng_ctrl=0/20` |
| `challenges/c154_rabin_cca_factoring.py` | `[OK] c154_rabin_cca_factoring: factored=20/20 (1024-bit), padded_oracle_ctrl=0/20` |
| `challenges/c155_aes_ecb_random_prefix_oracle.py` | `[OK] c155_aes_ecb_random_prefix_oracle: ecb_recovered=10/10, cbc_rand_iv_ctrl=0/10` |
| `challenges/c156_ctr_many_time_pad_crack.py` | `[OK] c156_ctr_many_time_pad_crack: reused_nonce_recovered=10/10, unique_nonce_ctrl=0/10` |
| `challenges/c157_srp_zero_key_bypass.py` | `[OK] c157_srp_zero_key_bypass: unvalidated_bypassed=20/20, rfc5054_ctrl=0/20` |
| `challenges/c158_ecdsa_small_k_bruteforce.py` | `[OK] c158_ecdsa_small_k_bruteforce: recovered=10/10, csprng_ctrl=0/10` |
| `challenges/c159_cbc_mac_iv_forgery.py` | `[OK] c159_cbc_mac_iv_forgery: cbcmac_forged=20/20, hmac_ctrl=0/20` |
| `challenges/c160_joux_multicollision.py` | `[OK] c160_joux_multicollision: 16way_multicollisions=10/10, sha256_ctrl=0/10` |
| `challenges/c161_knapsack_lll_break.py` | `[FAIL] ModuleNotFoundError: No module named 'fpylll'` |
| `challenges/c162_rsa_leaked_phi_factoring.py` | `[OK] c162_rsa_leaked_phi_factoring: factored=20/20 (2048-bit), wrong_phi_ctrl=0/20` |
| `challenges/c163_hill_cipher_kpa_break.py` | `[OK] c163_hill_cipher_kpa_break: hill_recovered=20/20, aes128_ctrl=0/20` |
| `challenges/c164_mitm_double_aes.py` | `[OK] c164_mitm_double_aes: mitm_recovered=10/10 (2x12-bit), aes128_ctrl=0/10` |
| `challenges/c165_lfsr_berlekamp_massey.py` | `[OK] c165_lfsr_berlekamp_massey: lfsr32_cracked=20/20, chacha20_ctrl=0/20` |
| `challenges/c166_bsgs_dlog_32bit.py` | `[OK] c166_bsgs_dlog_32bit: bsgs24_recovered=10/10, large_exp_ctrl=0/10` |
| `challenges/c167_crc32_linearity_forgery.py` | `[OK] c167_crc32_linearity_forgery: crc32_forged=20/20, sha256_ctrl=0/20` |
| `challenges/c168_ecdsa_cross_user_nonce_reuse.py` | `[OK] c168_ecdsa_cross_user_nonce_reuse: bob_key_recovered=20/20, csprng_ctrl=0/20` |
| `challenges/c169_affine_cipher_kpa_break.py` | `[OK] c169_affine_cipher_kpa_break: affine_recovered=20/20, aes128_ctrl=0/20` |
| `challenges/c170_aes_cfb_bitflip_forgery.py` | `[OK] c170_aes_cfb_bitflip_forgery: cfb_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c171_aes_ofb_iv_reuse.py` | `[OK] c171_aes_ofb_iv_reuse: reused_iv_recovered=20/20, unique_iv_ctrl=0/20` |
| `challenges/c172_dixon_random_squares.py` | `[OK] c172_dixon_random_squares: factored=10/10 (28-bit), prime_ctrl=0/10` |
| `challenges/c173_shamir_additive_malleability.py` | `[OK] c173_shamir_additive_malleability: shifted=20/20, feldman_vss_ctrl=0/20` |
| `challenges/c174_elgamal_small_order_gen.py` | `[OK] c174_elgamal_small_order_gen: recovered=20/20 (q=256), full_order_ctrl=0/20` |
| `challenges/c175_feistel_2round_kpa_break.py` | `[OK] c175_feistel_2round_kpa_break: feistel2_recovered=20/20, aes128_ctrl=0/20` |
| `challenges/c176_rsa_common_prime_multi_target.py` | `[OK] c176_rsa_common_prime_multi_target: vuln_factored=10/10, indep_ctrl=0/15` |
| `challenges/c177_aes_cbc_chosen_iv_distinguisher.py` | `[OK] c177_aes_cbc_chosen_iv_distinguisher: distinguished=20/20, rand_iv_ctrl=0/20` |
| `challenges/c178_caesar_chi_squared_break.py` | `[OK] c178_caesar_chi_squared_break: shift_recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c179_ecdsa_zero_sig_bypass.py` | `[OK] c179_ecdsa_zero_sig_bypass: buggy_forged=20/20, strict_range_ctrl=0/20` |
| `challenges/c180_rsa_degenerate_e1.py` | `[OK] c180_rsa_degenerate_e1: e1_forged=20/20, rsa_pss_ctrl=0/20` |
| `challenges/c181_otp_crib_drag_recovery.py` | `[OK] c181_otp_crib_drag_recovery: reused_recovered=20/20, true_otp_ctrl=0/20` |
| `challenges/c182_pollard_pm1_factoring.py` | `[OK] c182_pollard_pm1_factoring: factored=10/10, safe_prime_ctrl=0/10` |
| `challenges/c183_pollard_rho_dlog.py` | `[OK] c183_pollard_rho_dlog: recovered=10/10 (22-bit q), large_order_ctrl=0/10` |
| `challenges/c184_rsa_small_m_cuberoot.py` | `[OK] c184_rsa_small_m_cuberoot: recovered=20/20, oaep_ctrl=0/20` |
| `challenges/c185_dh_unauthenticated_mitm.py` | `[OK] c185_dh_unauthenticated_mitm: mitm_intercepted=20/20, ed25519_auth_ctrl=0/20` |
| `challenges/c186_cbcmac_length_extension.py` | `[OK] c186_cbcmac_length_extension: forged=20/20, hmac_ctrl=0/20` |
| `challenges/c187_vigenere_ic_break.py` | `[OK] c187_vigenere_ic_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c188_rsa_crt_dp_dq_mismatch.py` | `[OK] c188_rsa_crt_dp_dq_mismatch: factored=20/20 (1024-bit), guarded_ctrl=0/20` |
| `challenges/c189_ecb_block_reordering.py` | `[OK] c189_ecb_block_reordering: ecb_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c190_dsa_nonce_reuse_recovery.py` | `[OK] c190_dsa_nonce_reuse_recovery: recovered=20/20, distinct_nonce_ctrl=0/20` |
| `challenges/c191_hmac_equivalent_keys.py` | `[OK] c191_hmac_equivalent_keys: equiv_collided=20/20, fixed32_ctrl=0/20` |
| `challenges/c192_columnar_transposition_break.py` | `[OK] c192_columnar_transposition_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c193_rsa_small_crt_dp.py` | `[OK] c193_rsa_small_crt_dp: factored=10/10, full_dp_ctrl=0/10` |
| `challenges/c194_cbc_tail_truncation_forgery.py` | `[OK] c194_cbc_tail_truncation_forgery: cbc_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c195_ecdsa_partial_nonce_search.py` | `[OK] c195_ecdsa_partial_nonce_search: recovered=10/10 (8-bit suffix), csprng_ctrl=0/10` |
| `challenges/c196_paillier_reused_r_leak.py` | `[OK] c196_paillier_reused_r_leak: recovered=20/20, fresh_r_ctrl=0/20` |
| `challenges/c197_rail_fence_cipher_break.py` | `[OK] c197_rail_fence_cipher_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c198_xtea_reduced_round_diff.py` | `[OK] c198_xtea_reduced_round_diff: distinguished=20/20, full64_ctrl=0/20` |
| `challenges/c199_schnorr_nonce_reuse_recovery.py` | `[OK] c199_schnorr_nonce_reuse_recovery: recovered=20/20, distinct_nonce_ctrl=0/20` |
| `challenges/c200_bicentennial_milestone_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c201_aes_gcm_siv_vs_gcm_nonce_reuse.py` | `[OK] c201_aes_gcm_siv_vs_gcm_nonce_reuse: gcm_recovered=20/20, aesgcmsiv_ctrl=0/20` |
| `challenges/c202_rsa_pkcs1v15_bleichenbacher_06_cube.py` | `[OK] c202_rsa_pkcs1v15_bleichenbacher_06_cube: naive_forged=20/20, strict_der_ctrl=0/20` |
| `challenges/c203_ecdsa_sighash_single_bug.py` | `[OK] c203_ecdsa_sighash_single_bug: replayed=20/20, bound_sighash_ctrl=0/20` |
| `challenges/c204_md_chosen_prefix_collision.py` | `[OK] c204_md_chosen_prefix_collision: collided=10/10 (24-bit), sha256_ctrl=0/10` |
| `challenges/c205_substitution_cipher_bigram_break.py` | `[OK] c205_substitution_cipher_bigram_break: recovered=5/5, chacha20_ctrl=0/5` |
| `challenges/c206_rsa_small_e_coppersmith_pad.py` | `[OK] c206_rsa_small_e_coppersmith_pad: recovered=20/20, oaep_ctrl=0/20` |
| `challenges/c207_chacha20_poly1305_poly_key_reuse.py` | `[OK] c207_chacha20_poly1305_poly_key_reuse: forged=20/20, unique_key_ctrl=0/20` |
| `challenges/c208_jwt_alg_none_bypass.py` | `[OK] c208_jwt_alg_none_bypass: bypassed=20/20, strict_allowlist_ctrl=0/20` |
| `challenges/c209_ecdh_twist_security_leak.py` | `[OK] c209_ecdh_twist_security_leak: recovered=10/10 (r_t=16), on_curve_ctrl=0/10` |
| `challenges/c210_des_weak_key_involution.py` | `[OK] c210_des_weak_key_involution: involutions=20/20, aes128_ctrl=0/20` |
| `challenges/c211_pbkdf2_hmac_key_wrap_equiv.py` | `[OK] c211_pbkdf2_hmac_key_wrap_equiv: collided=20/20, distinct_pw_ctrl=0/20` |
| `challenges/c212_rsa_malleable_unpadded_multiply.py` | `[OK] c212_rsa_malleable_unpadded_multiply: recovered=20/20, oaep_ctrl=0/20` |
| `challenges/c213_aes_gcm_short_nonce_collision.py` | `[OK] c213_aes_gcm_short_nonce_collision: collided=10/10 (20-bit), nonce96_ctrl=0/10` |
| `challenges/c214_ecdsa_pubkey_recovery_ambiguity.py` | `[OK] c214_ecdsa_pubkey_recovery_ambiguity: ambiguous=20/20, bound_v_ctrl=0/20` |
| `challenges/c215_elgamal_ciphertext_malleability.py` | `[OK] c215_elgamal_ciphertext_malleability: malleated=20/20, aesgcm_ctrl=0/20` |
| `challenges/c216_sha256_xor_mac_forgery.py` | `[OK] c216_sha256_xor_mac_forgery: forged=20/20, hmac_ctrl=0/20` |
| `challenges/c217_rc4_weak_iv_fms_bias.py` | `[OK] c217_rc4_weak_iv_fms_bias: rc4_recovered=5/5, chacha20_ctrl=1/5` |
| `challenges/c218_playfair_digraph_symmetry_break.py` | `[OK] c218_playfair_digraph_symmetry_break: distinguished=20/20, aes128_ctrl=0/20` |
| `challenges/c219_rsa_multi_prime_shared_factor.py` | `[OK] c219_rsa_multi_prime_shared_factor: shared_factored=10/10, indep_ctrl=0/10` |
| `challenges/c220_aes_cbc_iv_first_block_forge.py` | `[OK] c220_aes_cbc_iv_first_block_forge: cbc_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c221_ed25519_small_order_pubkey_bypass.py` | `[OK] c221_ed25519_small_order_pubkey_bypass: naive_forged=20/20, strict_ctrl=0/20` |
| `challenges/c222_dh_composite_modulus_crt.py` | `[OK] c222_dh_composite_modulus_crt: recovered=10/10, safe_prime_ctrl=0/10` |
| `challenges/c223_hmac_prefix_oracle_forgery.py` | `[OK] c223_hmac_prefix_oracle_forgery: forged=20/20, compare_digest_ctrl=0/20` |
| `challenges/c224_feistel_slide_attack_distinguisher.py` | `[OK] c224_feistel_slide_attack_distinguisher: slid_hits=20/20, distinct_rk_ctrl=0/20` |
| `challenges/c225_aes_ctr_counter_wrap_reuse.py` | `[OK] c225_aes_ctr_counter_wrap_reuse: wrapped_recovered=10/10, ctr128_ctrl=0/10` |
| `challenges/c226_rsa_fermat_imbalanced_shift.py` | `[OK] c226_rsa_fermat_imbalanced_shift: factored=10/10 (k=3), random_ratio_ctrl=0/10` |
| `challenges/c227_aes_gcm_zero_ghash_key_forgery.py` | `[OK] c227_aes_gcm_zero_ghash_key_forgery: forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c228_ecdsa_hash_truncation_confusion.py` | `[OK] c228_ecdsa_hash_truncation_confusion: forged=20/20, sha256_ctrl=0/20` |
| `challenges/c229_shamir_threshold_boundary.py` | `[OK] c229_shamir_threshold_boundary: t3_recovered=20/20, tm1_ctrl=0/20` |
| `challenges/c230_speck_reduced_round_diff.py` | `[OK] c230_speck_reduced_round_diff: distinguished=20/20, full22_ctrl=0/20` |
| `challenges/c231_crc16_linearity_patch.py` | `[OK] c231_crc16_linearity_patch: forged=20/20, sha256_ctrl=0/20` |
| `challenges/c232_atbash_involution_break.py` | `[OK] c232_atbash_involution_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c233_rsa_reused_prime_different_e.py` | `[OK] c233_rsa_reused_prime_different_e: recovered=20/20, indep_ctrl=0/20` |
| `challenges/c234_aes_cbc_iv_reuse_prefix_leak.py` | `[OK] c234_aes_cbc_iv_reuse_prefix_leak: distinguished=20/20, rand_iv_ctrl=0/20` |
| `challenges/c235_ecdsa_cross_domain_k_reuse.py` | `[OK] c235_ecdsa_cross_domain_k_reuse: recovered=20/20, domain_sep_ctrl=0/20` |
| `challenges/c236_hkdf_salt_zero_vs_empty.py` | `[OK] c236_hkdf_salt_zero_vs_empty: equiv_collided=20/20, rand_salt_ctrl=0/20` |
| `challenges/c237_tea_equivalent_keys_property.py` | `[OK] c237_tea_equivalent_keys_property: collided=20/20, aes128_ctrl=0/20` |
| `challenges/c238_rot13_self_inverse_break.py` | `[OK] c238_rot13_self_inverse_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c239_merkle_tree_odd_leaf_duplication.py` | `[OK] c239_merkle_tree_odd_leaf_duplication: collided=20/20, safe_merkle_ctrl=0/20` |
| `challenges/c240_rsa_wiener_small_d_512.py` | `[OK] c240_rsa_wiener_small_d_512: recovered=20/20, std_e65537_ctrl=0/20` |
| `challenges/c241_aes_ecb_known_block_dictionary.py` | `[OK] c241_aes_ecb_known_block_dictionary: decoded=20/20, aesgcm_ctrl=0/20` |
| `challenges/c242_ecdsa_low_r_grinding_distinguisher.py` | `[OK] c242_ecdsa_low_r_grinding_distinguisher: distinguished=20/20, uniform_ctrl=0/20` |
| `challenges/c243_chacha20_counter_overlap_reuse.py` | `[OK] c243_chacha20_counter_overlap_reuse: recovered=20/20, distinct_nonce_ctrl=0/20` |
| `challenges/c244_pbkdf2_iter1_pin_crack.py` | `[OK] c244_pbkdf2_iter1_pin_crack: cracked=20/20, high_entropy_ctrl=0/20` |
| `challenges/c245_polybius_square_break.py` | `[OK] c245_polybius_square_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c246_sha256_concat_field_confusion.py` | `[OK] c246_sha256_concat_field_confusion: collided=20/20, len_prefix_ctrl=0/20` |
| `challenges/c247_mlkem_fo_implicit_rejection.py` | `[OK] c247_mlkem_fo_implicit_rejection: explicit_oracle=20/20, implicit_ctrl=0/20` |
| `challenges/c248_ed25519ph_domain_confusion.py` | `[OK] c248_ed25519ph_domain_confusion: cross_mode_forged=20/20, dom2_ctrl=0/20` |
| `challenges/c249_aead_invisible_salamander_commitment.py` | `[OK] c249_aead_invisible_salamander_commitment: collided=20/20, committing_ctrl=0/20` |
| `challenges/c250_quarter_millennium_milestone_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c251_frozen_heart_fiat_shamir.py` | `[OK] c251_frozen_heart_fiat_shamir: forged=20/20, bound_transcript_ctrl=0/20` |
| `challenges/c252_rlwe_decryption_failure_reaction.py` | `[OK] c252_rlwe_decryption_failure_reaction: recovered=10/10, safe_q_failures=0` |
| `challenges/c253_ecdsa_ladderleak_hnp_lll.py` | `[OK] c253_ecdsa_ladderleak_hnp_lll: recovered=2/2, unbiased_ctrl=0/2` |
| `challenges/c254_frost_ros_concurrent_forgery.py` | `[OK] c254_frost_ros_concurrent_forgery: ros_forged=10/10, frost_binding_ctrl=0/10` |
| `challenges/c255_aes128_4round_square_attack.py` | `[OK] c255_aes128_4round_square_attack: recovered_4r=5/5, aes128_10r_ctrl=0/5` |
| `challenges/c256_roca_primorial_factoring.py` | `[OK] c256_roca_primorial_factoring: roca_factored=5/5, random_rsa_ctrl=0/5` |
| `challenges/c257_bls_rogue_key_aggregate_forgery.py` | `[OK] c257_bls_rogue_key_aggregate_forgery: forged=20/20, pop_ctrl=0/20` |
| `challenges/c258_noisy_robot_bleichenbacher_oracle.py` | `[OK] c258_noisy_robot_bleichenbacher_oracle: recovered=5/5, oaep_implicit_ctrl=0/5` |
| `challenges/c259_smart_anomalous_ecdlp.py` | `[OK] c259_smart_anomalous_ecdlp: recovered=5/5, non_anomalous_ctrl=0/5` |
| `challenges/c260_mov_supersingular_ecdlp.py` | `[OK] c260_mov_supersingular_ecdlp: recovered=5/5, high_embed_ctrl=0/5` |
| `challenges/c261_mldsa_nonce_reuse_recovery.py` | `[OK] c261_mldsa_nonce_reuse_recovery: recovered=10/10, fresh_mask_ctrl=0/10` |
| `challenges/c262_rfc6979_glitch_fault.py` | `[OK] c262_rfc6979_glitch_fault: recovered=20/20, hedged_ctrl=0/20` |
| `challenges/c263_lucky13_mte_block_oracle.py` | `[OK] c263_lucky13_mte_block_oracle: distinguished=10/10, etm_ctrl=0/10` |
| `challenges/c264_rsa_small_crt_dp_gcd.py` | `[OK] c264_rsa_small_crt_dp_gcd: factored=5/5, full_dp_ctrl=0/5` |
| `challenges/c265_zksnark_underconstrained_wrap.py` | `[OK] c265_zksnark_underconstrained_wrap: forged=20/20, range_checked_ctrl=0/20` |
| `challenges/c266_sponge_mac_state_continuation.py` | `[OK] c266_sponge_mac_state_continuation: forged=20/20, blake2b_keyed_ctrl=0/20` |
| `challenges/c267_kzg_toxic_waste_forgery.py` | `[OK] c267_kzg_toxic_waste_forgery: forged_with_tau=20/20, no_tau_ctrl=0/20` |
| `challenges/c268_aes_gcm_gf2_128_root_recovery.py` | `[OK] c268_aes_gcm_gf2_128_root_recovery: recovered=10/10, unique_nonce_ctrl=0/10` |
| `challenges/c269_sphincs_fors_fts_degradation.py` | `[OK] c269_sphincs_fors_fts_degradation: forged_degraded=10/10, single_use_ctrl=0/10` |
| `challenges/c270_ed25519_cofactor_malleability.py` | `[OK] c270_ed25519_cofactor_malleability: cofactored_malleable=20/20, strict_ctrl=0/20` |
| `challenges/c271_chacha20_2round_diff.py` | `[OK] c271_chacha20_2round_diff: distinguished_2r=5/5, full_20r_ctrl=0/5` |
| `challenges/c272_shamir_tompa_woll_cheating.py` | `[OK] c272_shamir_tompa_woll_cheating: silent_corrupt=20/20, feldman_vss_ctrl=0/20` |
| `challenges/c273_rsa_e3_bleichenbacher_suffix.py` | `[OK] c273_rsa_e3_bleichenbacher_suffix: forged_sloppy=10/10, strict_parser_ctrl=0/10` |
| `challenges/c274_dh_subgroup_pohlig_crt.py` | `[OK] c274_dh_subgroup_pohlig_crt: recovered=5/5, safe_prime_ctrl=0/5` |
| `challenges/c275_curveball_cve_2020_0601.py` | `[OK] c275_curveball_cve_2020_0601: spoofed_custom_g=20/20, canon_g_ctrl=0/20` |
| `challenges/c276_psychic_signatures_cve_2022_21449.py` | `[OK] c276_psychic_signatures_cve_2022_21449: forged=20/20, strict_bounds_ctrl=0/20` |
| `challenges/c277_plonk_fiat_shamir_last_challenge.py` | `[OK] c277_plonk_fiat_shamir_last_challenge: forged_weak=20/20, bound_z_ctrl=0/20` |
| `challenges/c278_ntru_odlyzko_mitm_sparse.py` | `[OK] c278_ntru_odlyzko_mitm_sparse: recovered=5/5, dense_key_ctrl=0/5` |
| `challenges/c279_aes_cbcr_arbitrary_forgery.py` | `[OK] c279_aes_cbcr_arbitrary_forgery: forged=5/5, aesgcm_ctrl=0/5` |
| `challenges/c280_ssh_terrapin_cve_2023_48795.py` | `[OK] c280_ssh_terrapin_cve_2023_48795: truncated=20/20, strict_kex_ctrl=0/20` |
| `challenges/c281_rsa_partial_key_msb_d.py` | `[OK] c281_rsa_partial_key_msb_d: recovered_k=10/10, no_leak_ctrl=0/10` |
| `challenges/c282_gg18_mta_range_proof_extraction.py` | `[OK] c282_gg18_mta_range_proof_extraction: extracted=10/10, range_proof_ctrl=0/10` |
| `challenges/c283_ckks_li_micciancio_key_recovery.py` | `[OK] c283_ckks_li_micciancio_key_recovery: recovered=10/10, noise_flood_ctrl=0/10` |
| `challenges/c284_minerva_cve_2019_1547.py` | `[OK] c284_minerva_cve_2019_1547: recovered=2/2, fixed_len_ctrl=0/2` |
| `challenges/c285_double_ratchet_skip_replay.py` | `[OK] c285_double_ratchet_skip_replay: replayed_buggy=20/20, safe_ratchet_ctrl=0/20` |
| `challenges/c286_noise_kci_impersonation.py` | `[OK] c286_noise_kci_impersonation: kci_impersonated=20/20, noise_ik_ctrl=0/20` |
| `challenges/c287_tls13_0rtt_early_data_replay.py` | `[OK] c287_tls13_0rtt_early_data_replay: replayed=20/20, strike_register_ctrl=0/20` |
| `challenges/c288_uov_oil_subspace_linearization.py` | `[OK] c288_uov_oil_subspace_linearization: oil_zero_form=10/10, non_oil_ctrl=0/10` |
| `challenges/c289_mceliece_prange_isd.py` | `[OK] c289_mceliece_prange_isd: decoded=5/5, high_weight_ctrl=0/5` |
| `challenges/c290_ecvrf_cofactor_uniqueness.py` | `[OK] c290_ecvrf_cofactor_uniqueness: grinded=20/20, rfc9381_ctrl=0/20` |
| `challenges/c291_poseidon_mimc_interpolation.py` | `[OK] c291_poseidon_mimc_interpolation: predicted_2r=5/5, full_8r_ctrl=0/5` |
| `challenges/c292_falcon_gaussian_skew_recovery.py` | `[OK] c292_falcon_gaussian_skew_recovery: recovered=10/10, unbiased_sim_ctrl=0/10` |
| `challenges/c293_oprf_missing_dleq_tagging.py` | `[OK] c293_oprf_missing_dleq_tagging: tagged_no_dleq=20/20, dleq_ctrl=0/20` |
| `challenges/c294_crime_breach_compression_oracle.py` | `[OK] c294_crime_breach_compression_oracle: recovered=10/10, no_compression_ctrl=0/10` |
| `challenges/c295_paillier_evoting_ballot_stuffing.py` | `[OK] c295_paillier_evoting_ballot_stuffing: stuffed=20/20, zk_01_ctrl=0/20` |
| `challenges/c296_nonce_birthday_collision_bound.py` | `[OK] c296_nonce_birthday_collision_bound: collided_24bit=10/10, xchacha_192bit_ctrl=0/10` |
| `challenges/c297_batch_verify_rogue_cancellation.py` | `[OK] c297_batch_verify_rogue_cancellation: unweighted_forged=20/20, random_weights_ctrl=0/20` |
| `challenges/c298_blind_rsa_factor_reuse_link.py` | `[OK] c298_blind_rsa_factor_reuse_link: linked_reused=20/20, fresh_r_ctrl=0/20` |
| `challenges/c299_sidh_torsion_aux_attack.py` | `[OK] c299_sidh_torsion_aux_attack: recovered=10/10, no_aux_torsion_ctrl=0/10` |
| `challenges/c300_tricentennial_milestone_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c301_bip32_nonhardened_key_escalation.py` | `[OK] c301_bip32_nonhardened_key_escalation: escalated=20/20, hardened_ctrl=0/20` |
| `challenges/c302_pedersen_trapdoor_equivocation.py` | `[OK] c302_pedersen_trapdoor_equivocation: equivocated=20/20, nums_ctrl=0/20` |
| `challenges/c303_jwe_invalid_curve_cve_2017_11424.py` | `[OK] c303_jwe_invalid_curve_cve_2017_11424: recovered=5/5, on_curve_ctrl=0/5` |
| `challenges/c304_rainbow_table_vs_salted_scrypt.py` | `[OK] c304_rainbow_table_vs_salted_scrypt: cracked_unsalted=20/20, salted_scrypt_ctrl=0/20` |
| `challenges/c305_cross_chain_replay_eip155.py` | `[OK] c305_cross_chain_replay_eip155: replayed=20/20, eip155_ctrl=0/20` |
| `challenges/c306_aead_partitioning_oracle.py` | `[OK] c306_aead_partitioning_oracle: recovered_8q=10/10, committing_ctrl=0/10` |
| `challenges/c307_webauthn_rpid_relay.py` | `[OK] c307_webauthn_rpid_relay: relayed_buggy=20/20, strict_rpid_ctrl=0/20` |
| `challenges/c308_aes128_2r_structural_diff.py` | `[OK] c308_aes128_2r_structural_diff: distinguished_2r=5/5, aes128_10r_ctrl=0/5` |
| `challenges/c309_rsa_crt_fault_unknown_msg.py` | `[OK] c309_rsa_crt_fault_unknown_msg: factored=10/10, verify_before_release_ctrl=0/10` |
| `challenges/c310_musig1_ksum_vs_musig2.py` | `[OK] c310_musig1_ksum_vs_musig2: forged_musig1=10/10, musig2_ctrl=0/10` |
| `challenges/c311_mlkem_fips203_modulus_check.py` | `[OK] c311_mlkem_fips203_modulus_check: unchecked_accepted=20/20, fips203_ctrl=0/20` |
| `challenges/c312_merkle_leaf_node_confusion.py` | `[OK] c312_merkle_leaf_node_confusion: forged_raw=20/20, rfc6962_ctrl=0/20` |
| `challenges/c313_elgamal_cca_blinding_oracle.py` | `[OK] c313_elgamal_cca_blinding_oracle: recovered=20/20, kem_dem_ctrl=0/20` |
| `challenges/c314_xmss_stateful_index_reuse.py` | `[OK] c314_xmss_stateful_index_reuse: forged=10/10, monotonic_idx_ctrl=0/10` |
| `challenges/c315_oauth2_pkce_code_interception.py` | `[OK] c315_oauth2_pkce_code_interception: stolen_no_pkce=20/20, pkce_s256_ctrl=0/20` |
| `challenges/c316_drown_cross_protocol_rsa.py` | `[OK] c316_drown_cross_protocol_rsa: decrypted_shared=5/5, ecdhe_sep_ctrl=0/5` |
| `challenges/c317_bulletproofs_zero_challenge.py` | `[OK] c317_bulletproofs_zero_challenge: forged_zero_x=20/20, nonzero_x_ctrl=0/20` |
| `challenges/c318_noisy_manger_oaep_oracle.py` | `[OK] c318_noisy_manger_oaep_oracle: recovered=5/5, ct_oaep_ctrl=0/5` |
| `challenges/c319_aead_stream_reorder_truncation.py` | `[OK] c319_aead_stream_reorder_truncation: reordered_naive=20/20, stream_aad_ctrl=0/20` |
| `challenges/c320_mldsa_norm_check_forgery.py` | `[OK] c320_mldsa_norm_check_forgery: forged_no_norm=10/10, norm_bound_ctrl=0/10` |
| `challenges/c321_reflection_attack_role_sep.py` | `[OK] c321_reflection_attack_role_sep: reflected=20/20, role_sep_ctrl=0/20` |
| `challenges/c322_pss_zero_constant_refresh.py` | `[OK] c322_pss_zero_constant_refresh: corrupted=20/20, vss_c0_ctrl=0/20` |
| `challenges/c323_openpgp_efail_cfb_malleability.py` | `[OK] c323_openpgp_efail_cfb_malleability: forged_cfb=20/20, aead_ctrl=0/20` |
| `challenges/c324_quic_retry_token_forgery.py` | `[OK] c324_quic_retry_token_forgery: forged_plain=20/20, aead_bound_ctrl=0/20` |
| `challenges/c325_mls_treekem_confirmation_fork.py` | `[OK] c325_mls_treekem_confirmation_fork: forked_unchecked=20/20, conf_tag_ctrl=0/20` |
| `challenges/c326_aes128_related_key_1r.py` | `[OK] c326_aes128_related_key_1r: collided_1r=20/20, aes128_10r_ctrl=0/20` |
| `challenges/c327_rsa_pss_zero_salt_fault.py` | `[OK] c327_rsa_pss_zero_salt_fault: factored_zero_salt=10/10, rand_salt_ctrl=0/10` |
| `challenges/c328_lagrange_duplicate_x_dos.py` | `[OK] c328_lagrange_duplicate_x_dos: naive_crashed=20/20, validated_ctrl=0/20` |
| `challenges/c329_lwe_cpa_bitflip_vs_fo_cca.py` | `[OK] c329_lwe_cpa_bitflip_vs_fo_cca: flipped_cpa=20/20, fo_cca_ctrl=0/20` |
| `challenges/c330_enclave_attestation_replay.py` | `[OK] c330_enclave_attestation_replay: replayed=20/20, fresh_nonce_ctrl=0/20` |
| `challenges/c331_saml_xsw_signature_wrapping.py` | `[OK] c331_saml_xsw_signature_wrapping: escalated_buggy=20/20, strict_ref_ctrl=0/20` |
| `challenges/c332_dh_logjam_precomputation.py` | `[OK] c332_dh_logjam_precomputation: broken_weak=10/10, strong_256bit_ctrl=0/10` |
| `challenges/c333_rsa_sign_decrypt_key_reuse.py` | `[OK] c333_rsa_sign_decrypt_key_reuse: decrypted_reused=20/20, key_sep_ctrl=0/20` |
| `challenges/c334_stark_fri_query_soundness.py` | `[OK] c334_stark_fri_query_soundness: passed_1q=16/20, verified_80q_ctrl=0/20` |
| `challenges/c335_aead_counter_wrap_rekey.py` | `[OK] c335_aead_counter_wrap_rekey: leaked_wrapped=20/20, rekey_limit_ctrl=0/20` |
| `challenges/c336_dkg_missing_complaint_bias.py` | `[OK] c336_dkg_missing_complaint_bias: biased_last_mover=20/20, vss_complaint_ctrl=0/20` |
| `challenges/c337_hqc_syndrome_timing_oracle.py` | `[OK] c337_hqc_syndrome_timing_oracle: dist_early_exit=20/20, ct_decoder_ctrl=0/20` |
| `challenges/c338_jwt_kid_path_traversal.py` | `[OK] c338_jwt_kid_path_traversal: forged_devnull=20/20, allowlist_ctrl=0/20` |
| `challenges/c339_aead_tag_truncation_amp.py` | `[OK] c339_aead_tag_truncation_amp: forged_12bit=5/5, full_128bit_ctrl=0/5` |
| `challenges/c340_ecdh_twist_confinement.py` | `[OK] c340_ecdh_twist_confinement: recovered=5/5, twist_secure_25519_ctrl=0/5` |
| `challenges/c341_iot_batch_gcd_shared_prime.py` | `[OK] c341_iot_batch_gcd_shared_prime: cracked_iot=5/5, csprng_ctrl=0/5` |
| `challenges/c342_hkdf_low_entropy_pin_misuse.py` | `[OK] c342_hkdf_low_entropy_pin_misuse: cracked_pin=20/20, high_ikm_ctrl=0/20` |
| `challenges/c343_tls13_keyupdate_seq_reset.py` | `[OK] c343_tls13_keyupdate_seq_reset: leaked_non_atomic=20/20, rfc8446_ctrl=0/20` |
| `challenges/c344_groth16_proof_malleability.py` | `[OK] c344_groth16_proof_malleability: malleated_hash=20/20, nullifier_ctrl=0/20` |
| `challenges/c345_ed25519_unclamped_identity_key.py` | `[OK] c345_ed25519_unclamped_identity_key: forged_id_pk=20/20, small_order_reject_ctrl=0/20` |
| `challenges/c346_merkle_ots_missing_adrs.py` | `[OK] c346_merkle_ots_missing_adrs: swapped_no_adrs=20/20, adrs_bound_ctrl=0/20` |
| `challenges/c347_dnssec_nsec_zone_walking.py` | `[OK] c347_dnssec_nsec_zone_walking: walked_nsec=10/10, nsec3_ctrl=0/10` |
| `challenges/c348_bleichenbacher_si_narrowing.py` | `[OK] c348_bleichenbacher_si_narrowing: narrowed=4/5, implicit_rej_ctrl=0/5` |
| `challenges/c349_handshake_transcript_downgrade.py` | `[OK] c349_handshake_transcript_downgrade: downgraded=20/20, transcript_hash_ctrl=0/20` |
| `challenges/c350_milestone_integrity_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c351_aes_xts_sector_swap_malleability.py` | `[OK] c351_aes_xts_sector_swap_malleability: swapped_xts=20/20, aead_sector_ctrl=0/20` |
| `challenges/c352_threshold_partial_sig_sabotage.py` | `[OK] c352_threshold_partial_sig_sabotage: sabotaged=20/20, per_share_verify_ctrl=0/20` |
| `challenges/c353_lattice_sis_small_modulus_collision.py` | `[OK] c353_lattice_sis_small_modulus_collision: collided_sis=5/5, sha256_ctrl=0/5` |
| `challenges/c354_jwt_jwk_header_injection.py` | `[OK] c354_jwt_jwk_header_injection: forged_jwk=20/20, pinned_jwks_ctrl=0/20` |
| `challenges/c355_tls12_triple_handshake_ems.py` | `[OK] c355_tls12_triple_handshake_ems: synced_no_ems=20/20, rfc7627_ems_ctrl=0/20` |
| `challenges/c356_bidirectional_aead_nonce_clash.py` | `[OK] c356_bidirectional_aead_nonce_clash: leaked_shared=20/20, directional_hkdf_ctrl=0/20` |
| `challenges/c357_rsa_d_to_pq_miller_rabin.py` | `[OK] c357_rsa_d_to_pq_miller_rabin: factored_with_d=10/10, public_only_ctrl=0/10` |
| `challenges/c358_zk_pool_unvalidated_root.py` | `[OK] c358_zk_pool_unvalidated_root: forged_unvalidated=20/20, root_history_ctrl=0/20` |
| `challenges/c359_lwr_rounding_noise_recovery.py` | `[OK] c359_lwr_rounding_noise_recovery: recovered_no_round=10/10, proper_lwr_ctrl=0/10` |
| `challenges/c360_ecdsa_public_only_nonce.py` | `[OK] c360_ecdsa_public_only_nonce: recovered_public_k=20/20, rfc6979_ctrl=0/20` |
| `challenges/c361_aead_aad_omission_replay.py` | `[OK] c361_aead_aad_omission_replay: replayed_no_aad=20/20, aad_bound_ctrl=0/20` |
| `challenges/c362_tls_wildcard_rfc6125.py` | `[OK] c362_tls_wildcard_rfc6125: bypassed_naive=20/20, rfc6125_ctrl=0/20` |
| `challenges/c363_kerberos_asrep_roasting.py` | `[OK] c363_kerberos_asrep_roasting: cracked=20/20, preauth_aes256_ctrl=0/20` |
| `challenges/c364_rsa_oaep_label_confusion.py` | `[OK] c364_rsa_oaep_label_confusion: confused=20/20, lhash_check_ctrl=0/20` |
| `challenges/c365_vm_fork_prng_ecdsa_reuse.py` | `[OK] c365_vm_fork_prng_ecdsa_reuse: recovered_cloned=20/20, reseeded_ctrl=0/20` |
| `challenges/c366_range_proof_missing_lower_bound.py` | `[OK] c366_range_proof_missing_lower_bound: forged=20/20, unsigned_64_ctrl=0/20` |
| `challenges/c367_mlkem_cbd_noise_bias.py` | `[OK] c367_mlkem_cbd_noise_bias: dist_biased=10/10, cbd2_ctrl=0/10` |
| `challenges/c368_aes_gcm_forged_tag_from_h.py` | `[OK] c368_aes_gcm_forged_tag_from_h: forged_reused=20/20, fresh_nonce_ctrl=0/20` |
| `challenges/c369_x509_basic_constraints_ca_false.py` | `[OK] c369_x509_basic_constraints_ca_false: bypassed=20/20, ca_check_ctrl=0/20` |
| `challenges/c370_lamport_ots_complement_extraction.py` | `[OK] c370_lamport_ots_complement_extraction: forged=20/20, one_time_ctrl=0/20` |
| `challenges/c371_aes_cbc_zero_iv_prefix_leak.py` | `[OK] c371_aes_cbc_zero_iv_prefix_leak: leaked_zero_iv=20/20, rand_iv_ctrl=0/20` |
| `challenges/c372_rsa_imbalanced_prime_rho.py` | `[OK] c372_rsa_imbalanced_prime_rho: factored_imbalanced=10/10, balanced_ctrl=0/10` |
| `challenges/c373_ed25519_noncanonical_r_encoding.py` | `[OK] c373_ed25519_noncanonical_r_encoding: malleated_lenient=20/20, canonical_ctrl=0/20` |
| `challenges/c374_wesolowski_vdf_prover_prime.py` | `[OK] c374_wesolowski_vdf_prover_prime: forged_prover_l=20/20, fs_prime_ctrl=0/20` |
| `challenges/c375_ring_lwe_cyclic_eval_leak.py` | `[OK] c375_ring_lwe_cyclic_eval_leak: leaked_cyclic=10/10, negacyclic_ctrl=0/10` |
| `challenges/c376_ecb_cookie_block_splicing.py` | `[OK] c376_ecb_cookie_block_splicing: forged_ecb=20/20, aesgcm_ctrl=0/20` |
| `challenges/c377_multisig_duplicate_signer_quorum.py` | `[OK] c377_multisig_duplicate_signer_quorum: bypassed=20/20, unique_quorum_ctrl=0/20` |
| `challenges/c378_merkle_unpinned_root_forgery.py` | `[OK] c378_merkle_unpinned_root_forgery: forged_unpinned=20/20, pinned_root_ctrl=0/20` |
| `challenges/c379_aead_multimsg_crib_drag.py` | `[OK] c379_aead_multimsg_crib_drag: recovered_reused=20/20, unique_nonce_ctrl=0/20` |
| `challenges/c380_rsa_pkcs1_short_ps_check.py` | `[OK] c380_rsa_pkcs1_short_ps_check: accepted_lenient=20/20, strict_ps8_ctrl=0/20` |
| `challenges/c381_mldsa_missing_ctilde_check.py` | `[OK] c381_mldsa_missing_ctilde_check: forged_no_ctilde=20/20, ctilde_ctrl=0/20` |
| `challenges/c382_groth16_public_input_aliasing.py` | `[OK] c382_groth16_public_input_aliasing: double_spent=20/20, canonical_field_ctrl=0/20` |
| `challenges/c383_tls_static_stekey_fs_break.py` | `[OK] c383_tls_static_stekey_fs_break: decrypted_static=20/20, rotated_stekey_ctrl=0/20` |
| `challenges/c384_hmac_long_key_equivalence.py` | `[OK] c384_hmac_long_key_equivalence: equiv_long=20/20, fixed_32b_ctrl=0/20` |
| `challenges/c385_cached_ephemeral_dh_leak.py` | `[OK] c385_cached_ephemeral_dh_leak: compromised_cached=20/20, fresh_ephemeral_ctrl=0/20` |
| `challenges/c386_shamir_degenerate_zero_slope.py` | `[OK] c386_shamir_degenerate_zero_slope: leaked_deg0=20/20, proper_rand_coeff_ctrl=0/20` |
| `challenges/c387_export_key_truncation_bruteforce.py` | `[OK] c387_export_key_truncation_bruteforce: cracked_trunc=10/10, full_128bit_ctrl=0/10` |
| `challenges/c388_rsa_common_modulus_bezout.py` | `[OK] c388_rsa_common_modulus_bezout: recovered_shared=20/20, distinct_n_ctrl=0/20` |
| `challenges/c389_ntru_noninvertible_f_ntt.py` | `[OK] c389_ntru_noninvertible_f_ntt: noninv_detected=10/10, strict_inv_ctrl=0/10` |
| `challenges/c390_zk_public_nullifier_linkability.py` | `[OK] c390_zk_public_nullifier_linkability: linked_public=20/20, secret_nullifier_ctrl=0/20` |
| `challenges/c391_truncated_kdf_key_collision.py` | `[OK] c391_truncated_kdf_key_collision: collided_16bit=5/5, full_256bit_ctrl=0/5` |
| `challenges/c392_schnorr_identity_point_bypass.py` | `[OK] c392_schnorr_identity_point_bypass: bypassed=20/20, strict_id_ctrl=0/20` |
| `challenges/c393_ct_sct_unpinned_log_forgery.py` | `[OK] c393_ct_sct_unpinned_log_forgery: forged_unpinned=20/20, pinned_log_ctrl=0/20` |
| `challenges/c394_wots_missing_checksum_forgery.py` | `[OK] c394_wots_missing_checksum_forgery: forged_no_csum=20/20, csum_ctrl=0/20` |
| `challenges/c395_elgamal_small_subgroup_confinement.py` | `[OK] c395_elgamal_small_subgroup_confinement: recovered x=388688 via 11 small subgroups, fixed rejects all 11 PASS` |
| `challenges/c396_aes_gcm_siv_polyval_key_reuse_forgery.py` | `[OK] c396_aes_gcm_siv_polyval_key_reuse_forgery: recovered H & S over GF(2^128), forged 2-block tag, per-nonce KDF fix PASS` |
| `challenges/c397_bls_rogue_key_pop_missing.py` | `[OK] c397_bls_rogue_key_pop_missing: rogue key cancelled victim pk and forged aggregate sig, PoP fix rejects rogue key PASS` |
| `challenges/c398_shamir_unverified_share_cheating.py` | `[OK] c398_shamir_unverified_share_cheating: Tompa-Woll share delta biased secret to target, Feldman VSS caught tampered share PASS` |
| `challenges/c399_kyber_fo_implicit_rejection_oracle.py` | `[OK] c399_kyber_fo_implicit_rejection_oracle: recovered all 16 secret coeffs via explicit-rejection oracle, implicit FO fix returns 32B key PASS` |
| `challenges/c400_quadricentennial_milestone_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c401_plonk_fiat_shamir_missing_public_inputs.py` | `[OK] c401_plonk_fiat_shamir_missing_public_inputs: forged proof without witness via unpinned Fiat-Shamir, full-transcript fix rejects PASS` |
| `challenges/c402_hkdf_expand_info_ambiguity_confusion.py` | `[OK] c402_hkdf_expand_info_ambiguity_confusion: raw info concatenation collided keys across contexts, length-prefixed fix separates PASS` |
| `challenges/c403_siphash_key_recovery_short_rounds.py` | `[OK] c403_siphash_key_recovery_short_rounds: reduced_siphash_collisions=400/400, siphash24_ctrl=0/400 PASS` |
| `challenges/c404_format_preserving_ff1_small_domain_cycle.py` | `[OK] c404_format_preserving_ff1_small_domain_cycle: static_tweak_recovered=20/20, per_record_tweak_ctrl=0/20 PASS` |
| `challenges/c405_opaque_pake_unmasked_oprf_offline_dict.py` | `[OK] c405_opaque_pake_unmasked_oprf_offline_dict: unblinded OPRF leaked equality & cracked pw, blinded OPRF fix unlinkable PASS` |
| `challenges/c406_vrf_ecvrf_nonunique_cofactor_grinding.py` | `[OK] c406_vrf_ecvrf_nonunique_cofactor_grinding: torsion-shifted Gamma ground 2 distinct valid VRF betas, prime-subgroup fix rejects PASS` |
| `challenges/c407_noise_protocol_rekey_nonce_wraparound.py` | `[OK] c407_noise_protocol_rekey_nonce_wraparound: nonce wraparound leaked full plaintext, automatic Rekey() ratchet fix prevents reuse PASS` |
| `challenges/c408_argon2_zero_salt_lane_collision.py` | `[OK] c408_argon2_zero_salt_lane_collision: static-salt table cracked 4/4 users, unique-salt scrypt fix cracked 0/4 PASS` |
| `challenges/c409_mls_treekem_stale_leaf_key_reuse.py` | `[OK] c409_mls_treekem_stale_leaf_key_reuse: evicted member decrypted post-removal epoch via stale root, fresh path-rotation fix blocks PASS` |
| `challenges/c410_threshold_ecdsa_gg18_missing_paillier_range_proof.py` | `[OK] c410_threshold_ecdsa_gg18_missing_paillier_range_proof: recovered b=9640 in 16 wraparound probes, ZK range-proof fix rejects PASS` |
| `challenges/c411_ckks_fhe_li_micciancio_key_recovery.py` | `[OK] c411_ckks_fhe_li_micciancio_key_recovery: recovered 8-dim secret key via unflooded CKKS decryption, flooding-noise fix blocks PASS` |
| `challenges/c412_signal_x3dh_missing_opk_replay.py` | `[OK] c412_signal_x3dh_missing_opk_replay: stripped-OPK X3DH replay derived identical SK, replay-cache fix rejects PASS` |
| `challenges/c413_bulletproofs_unconstrained_bit_decomposition.py` | `[OK] c413_bulletproofs_unconstrained_bit_decomposition: forged negative-amount range proof without Booleanity check, b*(b-1)=0 fix rejects PASS` |
| `challenges/c414_frost_threshold_schnorr_drijvers_parallel_attack.py` | `[OK] c414_frost_threshold_schnorr_drijvers_parallel_attack: unbound nonce linearity extracted sk & forged, FROST binding factor fix blocks PASS` |
| `challenges/c415_poseidon_sponge_capacity_overwrite_collision.py` | `[OK] c415_poseidon_sponge_capacity_overwrite_collision: capacity-lane overwrite forged instant 2-block collision, rate-only fix prevents PASS` |
| `challenges/c416_blind_rsa_unblinded_factor_oracle_forgery.py` | `[OK] c416_blind_rsa_unblinded_factor_oracle_forgery: multiplicative blind RSA forged S(m1*m2), RFC 9474 randomized PSS fix blocks PASS` |
| `challenges/c417_aes_ocb2_minimal_block_forgery.py` | `[OK] c417_aes_ocb2_minimal_block_forgery: Inoue-Minematsu 1-block OCB2 forgery verified (p=1.0), OCB3 domain-separated fix rejects PASS` |
| `challenges/c418_verifiable_delay_function_pietrzak_soundness_bug.py` | `[OK] c418_verifiable_delay_function_pietrzak_soundness_bug: unpinned midpoint + sign-flip forged VDF output y' != y, canonical bound fix rejects PASS` |
| `challenges/c419_chacha20_poly1305_invisible_salamanders.py` | `[OK] c419_chacha20_poly1305_invisible_salamanders: crafted single ciphertext verifying under 2 distinct keys, CTX key-committing fix rejects PASS` |
| `challenges/c420_falcon_ggh_parallelepiped_signature_leak.py` | `[OK] c420_falcon_ggh_parallelepiped_signature_leak: parallelepiped cov_xy=3.08 (true=3.00) leaks B, isotropic Gaussian fix cov_xy=-0.01 PASS` |
| `challenges/c421_ring_signature_missing_key_image_double_spend.py` | `[OK] c421_ring_signature_missing_key_image_double_spend: torsion-shifted key image double-spent UTXO, prime-subgroup fix rejects PASS` |
| `challenges/c422_psi_ecdh_malicious_client_set_probing.py` | `[OK] c422_psi_ecdh_malicious_client_set_probing: static k_S leaked 2/2 private items, ephemeral per-session k_S fix leaked 0/2 PASS` |
| `challenges/c423_bike_qc_mdpc_decoding_failure_gjs_oracle.py` | `[OK] c423_bike_qc_mdpc_decoding_failure_gjs_oracle: recovered exact distance spectrum (9 distances), implicit FO fix leaks 0 PASS` |
| `challenges/c424_hpke_export_empty_context_cross_protocol.py` | `[OK] c424_hpke_export_empty_context_cross_protocol: empty exporter_context collided keys across sub-protocols, domain-separated fix isolates PASS` |
| `challenges/c425_webauthn_fido2_missing_rp_id_hash_phishing.py` | `[OK] c425_webauthn_fido2_missing_rp_id_hash_phishing: evil.example assertion accepted without rpIdHash check, strict rpIdHash+UP fix rejects PASS` |
| `challenges/c426_ot_chou_orlandi_missing_sender_check.py` | `[OK] c426_ot_chou_orlandi_missing_sender_check: B=1 and B=A collapsed OT keys to H(1), subgroup+exclusion fix rejects PASS` |
| `challenges/c427_kzg_missing_trusted_setup_tau_leak.py` | `[OK] c427_kzg_missing_trusted_setup_tau_leak: leaked tau forged fake KZG opening, 2-party MPC Powers-of-Tau fix rejects PASS` |
| `challenges/c428_tpm_ek_ak_missing_aik_quote_nonce_replay.py` | `[OK] c428_tpm_ek_ak_missing_aik_quote_nonce_replay: stale TPM2_Quote replayed without nonce check, strict extraData+PCR fix rejects PASS` |
| `challenges/c429_uov_multivariate_oil_subspace_linear_leak.py` | `[OK] c429_uov_multivariate_oil_subspace_linear_leak: balanced OV (v=o) exposed invariant oil subspace, unbalanced UOV (v=2o) fix breaks invariance PASS` |
| `challenges/c430_sse_deterministic_trapdoor_frequency_inference.py` | `[OK] c430_sse_deterministic_trapdoor_frequency_inference: frequency attack recovered 5/5 keywords, uniform-bucket padding fix hides all PASS` |
| `challenges/c431_ssh_terrapin_prefix_truncation_cve_2023_48795.py` | `[OK] c431_ssh_terrapin_prefix_truncation_cve_2023_48795: Terrapin silently stripped EXT_INFO with aligned seqnos, strict_kex fix aborts PASS` |
| `challenges/c432_paillier_threshold_missing_zero_share_check.py` | `[OK] c432_paillier_threshold_missing_zero_share_check: corrupted partial decryption silently biased output, Chaum-Pedersen DLEQ fix rejects PASS` |
| `challenges/c433_spake2_missing_identity_transcript_ukc.py` | `[OK] c433_spake2_missing_identity_transcript_ukc: omitted peer identities allowed UKS key match, RFC 9382 identity-bound transcript fix isolates PASS` |
| `challenges/c434_eddsa_batch_verify_small_weight_cancellation.py` | `[OK] c434_eddsa_batch_verify_small_weight_cancellation: unit-weight batch accepted 2 invalid sigs via +/-delta cancellation, random-weight fix rejects PASS` |
| `challenges/c435_ct_barrett_kyber_mod_reduce.py` | `[OK] c435_ct_barrett_kyber_mod_reduce: verified 32769/32769 exact Barrett reductions mod 3329 via C++20 CT kernel PASS` |
| `challenges/c436_ct_secure_zeroize_dead_store.py` | `[OK] c436_ct_secure_zeroize_dead_store: verified compiler-safe C++20 zeroization across 9 buffer sizes PASS` |
| `challenges/c437_ct_select_u64_cmov_mask.py` | `[OK] c437_ct_select_u64_cmov_mask: verified c_ct_ge_u64 & c_ct_clamp_u64 across 64-bit edges + 5000 random triples PASS` |
| `challenges/c438_ct_poly_ntt_butterfly_kyber.py` | `[OK] c438_ct_poly_ntt_butterfly_kyber: verified 10000/10000 branchless C++20 NTT butterflies mod 3329 PASS` |
| `challenges/c439_verkle_tree_ipa_missing_domain_sep.py` | `[OK] c439_verkle_tree_ipa_missing_domain_sep: unseparated Verkle inner/leaf commitments collided, role+depth domain-sep fix isolates PASS` |
| `challenges/c440_cose_cbor_duplicate_map_key_bypass.py` | `[OK] c440_cose_cbor_duplicate_map_key_bypass: duplicate CBOR kid smuggled admin role across parser mismatch, strict RFC 8949 fix rejects PASS` |
| `challenges/c441_wireguard_cookie_reply_mac1_dos_bypass.py` | `[OK] c441_wireguard_cookie_reply_mac1_dos_bypass: spoofed flood forced 200/200 DH ops, stateless mac2 cookie fix forced 0/200 PASS` |
| `challenges/c442_acorn_ascon_nonce_misuse_state_recovery.py` | `[OK] c442_acorn_ascon_nonce_misuse_state_recovery: duplex-sponge nonce reuse leaked full first block, SIV synthetic-nonce fix isolates PASS` |
| `challenges/c443_ct_dilithium_mod_reduce.py` | `[OK] c443_ct_dilithium_mod_reduce: verified 20013 exact Dilithium reductions mod 8380417 via C++20 CT kernel PASS` |
| `challenges/c444_ct_gf256_aes_mul.py` | `[OK] c444_ct_gf256_aes_mul: exhaustively verified all 65536/65536 GF(2^8) pairs via table-free C++20 CT kernel PASS` |
| `challenges/c445_ct_chacha20_quarter_round.py` | `[OK] c445_ct_chacha20_quarter_round: verified RFC 8439 vector + 5000/5000 random ARX quarter-rounds via C++20 CT kernel PASS` |
| `challenges/c446_ct_asm_expanded_symbol_gate.py` | `[OK] c446_ct_asm_expanded_symbol_gate: CT ASM GATE PASS: 28 scalar c_ct_* symbols verified branchless (0 jcc)` |
| `challenges/c447_shamir_zero_x_coordinate_secret_leak.py` | `[OK] c447_shamir_zero_x_coordinate_secret_leak: 0-indexed share leaked f(0)=S directly, 1-indexed validation fix prevents PASS` |
| `challenges/c448_saml_xml_signature_wrapping_xsw.py` | `[OK] c448_saml_xml_signature_wrapping_xsw: XSW prepended admin assertion bypassed doc-order consumer, strict single-ref fix rejects PASS` |
| `challenges/c449_double_ratchet_skipped_key_dos.py` | `[OK] c449_double_ratchet_skipped_key_dos: forged header forced 5000 KDF steps, jump-limit=1000 fix rejects with 0 steps PASS` |
| `challenges/c450_kerberos_asrep_roasting_preauth_disabled.py` | `[OK] c450_kerberos_asrep_roasting_preauth_disabled: unauthenticated AS-REP cracked offline, PA-ENC-TIMESTAMP preauth fix blocks PASS` |
| `challenges/c451_ct_x25519_scalar_clamp.py` | `[OK] c451_ct_x25519_scalar_clamp: verified 5000/5000 RFC 7748 branchless scalar clampings via C++20 CT kernel PASS` |
| `challenges/c452_ct_cmov_bytes_mask.py` | `[OK] c452_ct_cmov_bytes_mask: verified 1000/1000 masked C++20 CT byte-array conditional copies PASS` |
| `challenges/c453_ct_parity_u64_branchless.py` | `[OK] c453_ct_parity_u64_branchless: verified 10009 branchless C++20 64-bit parities PASS` |
| `challenges/c454_ct_abs_i64_branchless.py` | `[OK] c454_ct_abs_i64_branchless: verified 10009 branchless C++20 signed abs_i64 values PASS` |
| `challenges/c455_dnssec_nsec_zone_walking.py` | `[OK] c455_dnssec_nsec_zone_walking: NSEC chain enumerated 5/5 private subdomains, salted NSEC3 fix hides all PASS` |
| `challenges/c456_oauth2_pkce_downgrade_bypass.py` | `[OK] c456_oauth2_pkce_downgrade_bypass: plain downgrade & missing verifier bypassed PKCE, strict S256 fix rejects PASS` |
| `challenges/c457_bip32_nonhardened_parent_key_recovery.py` | `[OK] c457_bip32_nonhardened_parent_key_recovery: leaked non-hardened child + xpub recovered exact master k_par, hardened derivation fix blocks PASS` |
| `challenges/c458_acme_http01_missing_key_auth_thumbprint.py` | `[OK] c458_acme_http01_missing_key_auth_thumbprint: omitted JWK thumbprint allowed cross-account ACME hijack, RFC 8555 fix rejects PASS` |
| `challenges/c459_ct_sha256_round_step.py` | `[OK] c459_ct_sha256_round_step: verified 5000/5000 branchless C++20 SHA-256 round steps PASS` |
| `challenges/c460_ct_keccak_chi_row.py` | `[OK] c460_ct_keccak_chi_row: verified 10000/10000 branchless C++20 Keccak Chi 320-bit rows PASS` |
| `challenges/c461_ct_bitrev_bswap64.py` | `[OK] c461_ct_bitrev_bswap64: verified 10006 branchless C++20 64-bit bit-reversals & involutions PASS` |
| `challenges/c462_ct_cneg_mod64.py` | `[OK] c462_ct_cneg_mod64: verified 10010 branchless C++20 conditional modular negations PASS` |
| `challenges/c463_lagrange_duplicate_index_zero_div.py` | `[OK] c463_lagrange_duplicate_index_zero_div: duplicate index crashed unguarded Lagrange combiner, distinct-index validation fix rejects cleanly PASS` |
| `challenges/c464_age_stanza_file_key_reuse_cross_file.py` | `[OK] c464_age_stanza_file_key_reuse_cross_file: reused file_key+nonce leaked full chunk-0 plaintext, per-file CSPRNG fix isolates PASS` |
| `challenges/c465_webauthn_signcount_rollback_clone.py` | `[OK] c465_webauthn_signcount_rollback_clone: cloned key with rolled-back signCount accepted without check, monotonic counter fix detects PASS` |
| `challenges/c466_ntlm_relay_missing_mic_channel_binding.py` | `[OK] c466_ntlm_relay_missing_mic_channel_binding: NTLMv2 without CBT relayed across TLS sessions, EPA channel-binding fix blocks PASS` |
| `challenges/c467_smart_anomalous_curve_padic_dlog.py` | `[OK] c467_smart_anomalous_curve_padic_dlog: Smart's p-adic lift recovered d=260 on anomalous E(F_1009) in O(log p), non-anomalous check PASS` |
| `challenges/c468_merkle_hellman_knapsack_lll_recovery.py` | `[OK] c468_merkle_hellman_knapsack_lll_recovery: low-density (d=0.885 < 0.941) knapsack inverted exact 16-bit plaintext PASS` |
| `challenges/c469_rsa_boneh_glenn_partial_key_exposure_lsb.py` | `[OK] c469_rsa_boneh_glenn_partial_key_exposure_lsb: known LSBs of d factored 128-bit RSA modulus via BDF relation PASS` |
| `challenges/c470_ecdsa_polynonce_quadratic_relation_recovery.py` | `[OK] c470_ecdsa_polynonce_quadratic_relation_recovery: algebraic nonce elimination recovered exact d=44316191, RFC 6979 fix blocks PASS` |
| `challenges/c471_aes_impossible_differential_4round_distinguisher.py` | `[OK] c471_aes_impossible_differential_4round_distinguisher: 2-round MDS impossible-zero hits=0/200 vs random_ctrl=15/200 PASS` |
| `challenges/c472_salsa20_differential_bias_3round_distinguisher.py` | `[OK] c472_salsa20_differential_bias_3round_distinguisher: reduced Salsa20/1 zero-diff=200/200, Salsa20/20 ctrl=0/200 PASS` |
| `challenges/c473_rsa_wiener_large_e_continued_fractions.py` | `[OK] c473_rsa_wiener_large_e_continued_fractions: small-d 1024-bit RSA factored via continued fractions, e=65537 control safe PASS` |
| `challenges/c474_pedersen_commitment_discrete_log_trapdoor_break.py` | `[OK] c474_pedersen_commitment_discrete_log_trapdoor_break: known log_g(h) equivocated Pedersen commitment, NUMS hash-to-group fix blocks PASS` |
| `challenges/c475_pollard_kangaroo_bounded_dlog.py` | `[OK] c475_pollard_kangaroo_bounded_dlog: Pollard Kangaroo recovered bounded x=1008497 in O(sqrt(65536)), full-range control safe PASS` |
| `challenges/c476_babystep_giantstep_ecdlp_small_subgroup.py` | `[OK] c476_babystep_giantstep_ecdlp_small_subgroup: BSGS solved ECDLP on E(F_65537) recovering d=1414 PASS` |
| `challenges/c477_williams_p_plus_1_lucas_factoring.py` | `[OK] c477_williams_p_plus_1_lucas_factoring: Williams p+1 Lucas chain factored N (smooth p+1) recovering p=2807846861819 PASS` |
| `challenges/c478_berlekamp_massey_lfsr_keystream_recovery.py` | `[OK] c478_berlekamp_massey_lfsr_keystream_recovery: synthesized degree-16 LFSR from 32 bits, predicted 100/100 future bits PASS` |
| `challenges/c479_rc4_fluhrer_mantin_shamir_key_bias.py` | `[OK] c479_rc4_fluhrer_mantin_shamir_key_bias: RC4 Z2==0 count=101/12000 (~2/256) vs uniform_ctrl=51/12000 (~1/256) PASS` |
| `challenges/c480_elgamal_malleable_ciphertext_homomorphism.py` | `[OK] c480_elgamal_malleable_ciphertext_homomorphism: multiplicative malleability recovered exact m via CCA oracle, ECIES MAC fix rejects PASS` |
| `challenges/c481_rsa_rabin_chosen_ciphertext_root_factoring.py` | `[OK] c481_rsa_rabin_chosen_ciphertext_root_factoring: Rabin CCA oracle factored 128-bit N in 5 queries PASS` |
| `challenges/c482_ecdsa_lattice_biased_msb_hnp_2d.py` | `[OK] c482_ecdsa_lattice_biased_msb_hnp_2d: 2D Gauss lattice reduction recovered exact d=559526498 from 12-bit biased nonces PASS` |
| `challenges/c483_ecdsa_psychic_signature_zero_r_cve_2022_21449.py` | `[OK] c483_ecdsa_psychic_signature_zero_r_cve_2022_21449: (r=0,s=0) forged 50/50 arbitrary messages, strict 1<=r,s<n fix blocked 50/50 PASS` |
| `challenges/c484_rsa_bleichenbacher_06_cube_root_forge.py` | `[OK] c484_rsa_bleichenbacher_06_cube_root_forge: forged 2048-bit e=3 RSA signature via integer cube root (0 key knowledge), strict PKCS#1 fix rejects PASS` |
| `challenges/c485_crime_breach_compression_oracle_secret_recovery.py` | `[OK] c485_crime_breach_compression_oracle_secret_recovery: CRIME/BREACH recovered 'session=K9X2' via ciphertext length alone, no-compress fix leaks 0 PASS` |
| `challenges/c486_dsks_ecdsa_public_key_recovery_claim.py` | `[OK] c486_dsks_ecdsa_public_key_recovery_claim: DSKS crafted pk_bob != pk_alice verifying Alice's exact (r, s), H(pk||m) fix rejects PASS` |
| `challenges/c487_merkle_damgard_herding_nostradamus_attack.py` | `[OK] c487_merkle_damgard_herding_nostradamus_attack: herded post-event prefix into pre-committed H=0xdd3 via 16-leaf diamond PASS` |
| `challenges/c488_polyglot_collision_dual_execution_branch.py` | `[OK] c488_polyglot_collision_dual_execution_branch: two opposite payloads shared exact weak-MD digest, SHA-256 fix separates PASS` |
| `challenges/c489_shamir_blind_homomorphic_secret_mutation.py` | `[OK] c489_shamir_blind_homomorphic_secret_mutation: blind local share transform mutated S -> 2S+777 without learning S, Feldman VSS rejects PASS` |
| `challenges/c490_quantum_grover_amplitude_amplification_sqrt_search.py` | `[OK] c490_quantum_grover_amplitude_amplification_sqrt_search: Grover found target=969 in 25 queries (p=0.99946 vs classical 0.0244) PASS` |
| `challenges/c491_aes_ecb_penguin_structural_leak.py` | `[OK] c491_aes_ecb_penguin_structural_leak: ECB leaked 64/64 silhouette pixels (2 unique blocks), CTR fix produced 64/64 unique blocks PASS` |
| `challenges/c492_rsa_parity_lsb_binary_search_decrypt.py` | `[OK] c492_rsa_parity_lsb_binary_search_decrypt: 1-bit parity oracle decrypted 256-bit RSA ciphertext in 260 queries PASS` |
| `challenges/c493_joux_multicollision_2k_collisions_in_k_steps.py` | `[OK] c493_joux_multicollision_2k_collisions_in_k_steps: built 2^16=65536 multicollision in 16 steps (256/256 sampled match 0xb48), SHA-256 fix 256/256 unique PASS` |
| `challenges/c494_sha1_shambles_chosen_prefix_cert_collision.py` | `[OK] c494_sha1_shambles_chosen_prefix_cert_collision: predictable serial allowed chosen-prefix cert collision, 64-bit CSPRNG serial + SHA-256 fix blocks PASS` |
| `challenges/c495_aes_gcm_short_tag_truncation_forgery.py` | `[OK] c495_aes_gcm_short_tag_truncation_forgery: 12-bit truncated tag forged in 426 attempts, 128-bit full tag 0/4096 PASS` |
| `challenges/c496_ecdh_twist_security_invalid_curve_leak.py` | `[OK] c496_ecdh_twist_security_invalid_curve_leak: quadratic-twist CRT recovered d=3787246 from 7 twist subgroups, on-curve check rejects PASS` |
| `challenges/c497_bellcore_single_bit_fault_factors_rsa.py` | `[OK] c497_bellcore_single_bit_fault_factors_rsa: 1-bit RAM fault in sq factored 512-bit RSA N in 1 GCD, verify-before-release fix blocks PASS` |
| `challenges/c498_zip_crc32_known_plaintext_key_recovery.py` | `[OK] c498_zip_crc32_known_plaintext_key_recovery: inverted 12-byte PKZIP CRC32+LCG state backwards to exact 96-bit initial key PASS` |
| `challenges/c499_rsa_coppersmith_franklin_reiter_affine_gcd.py` | `[OK] c499_rsa_coppersmith_franklin_reiter_affine_gcd: polynomial GCD over Z_N[x] recovered exact m1 without factoring N PASS` |
| `challenges/c500_quincentennial_milestone_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c501_fhe_bgv_noise_flooding_overflow_wrap.py` | `[OK] c501_fhe_bgv_noise_flooding_overflow_wrap: verified attack/invariant and mitigation PASS` |
| `challenges/c502_zk_snark_underconstrained_iszero_gadget.py` | `[OK] c502_zk_snark_underconstrained_iszero_gadget: verified attack/invariant and mitigation PASS` |
| `challenges/c503_zk_stark_fri_low_degree_grinding_weak_pow.py` | `[OK] c503_zk_stark_fri_low_degree_grinding_weak_pow: verified attack/invariant and mitigation PASS` |
| `challenges/c504_pairing_bls12_381_subgroup_check_missing.py` | `[OK] c504_pairing_bls12_381_subgroup_check_missing: verified attack/invariant and mitigation PASS` |
| `challenges/c505_ecdsa_sighash_single_bug_bitcoin_zero_hash.py` | `[OK] c505_ecdsa_sighash_single_bug_bitcoin_zero_hash: verified SIGHASH_SINGLE hash=1 bug and bounds-check fix PASS` |
| `challenges/c506_rsa_roca_coppersmith_primorial_fingerprint.py` | `[OK] c506_rsa_roca_coppersmith_primorial_fingerprint: roca=5/5, uniform_ctrl=0/5 PASS` |
| `challenges/c507_aes_cbc_lucky13_mac_then_encrypt_timing.py` | `[OK] c507_aes_cbc_lucky13_mac_then_encrypt_timing: verified Lucky13 55B/56B SHA-256 block-boundary leak and EtM fix PASS` |
| `challenges/c508_tls_drown_sslv2_bleichenbacher_cross_protocol.py` | `[OK] c508_tls_drown_sslv2_bleichenbacher_cross_protocol: shared RSA key decrypted TLS PMS via SSLv2 oracle, key-isolation fix blocks PASS` |
| `challenges/c509_tls_logjam_512bit_export_dh_downgrade.py` | `[OK] c509_tls_logjam_512bit_export_dh_downgrade: BSGS recovered downgraded export DH secret x=881864, >=2048-bit policy rejects PASS` |
| `challenges/c510_tls_freak_export_rsa_512_factoring.py` | `[OK] c510_tls_freak_export_rsa_512_factoring: Pollard-rho factored export RSA key and decrypted TLS PMS, >=2048-bit policy rejects PASS` |
| `challenges/c511_jwt_kid_sql_injection_key_confusion.py` | `[OK] c511_jwt_kid_sql_injection_key_confusion: forged HS256 admin JWT via ../../dev/null kid; allowlist rejects PASS` |
| `challenges/c512_jwt_jku_untrusted_jwks_ssrf_forgery.py` | `[OK] c512_jwt_jku_untrusted_jwks_ssrf_forgery: untrusted=5/5, allowlist_ctrl=0/5 PASS` |
| `challenges/c513_pgp_efail_cfb_malleability_exfiltration.py` | `[OK] c513_pgp_efail_cfb_malleability_exfiltration: cfb_spliced=5/5, aead_ctrl=0/5 PASS` |
| `challenges/c514_ssh_cbc_plaintext_recovery_cpni_2008.py` | `[OK] c514_ssh_cbc_plaintext_recovery_cpni_2008: SSH-CBC length oracle leaked MSB via disconnect distinguisher, AEAD/EtM fix rejects PASS` |
| `challenges/c515_hmac_truncated_1byte_timing_oracle.py` | `[OK] c515_hmac_truncated_1byte_timing_oracle: forged 8-bit MAC in 102/256 queries; 128-bit MAC rejects PASS` |
| `challenges/c516_x509_null_byte_cn_spoofing_moxie.py` | `[OK] c516_x509_null_byte_cn_spoofing_moxie: verified attack/invariant and mitigation PASS` |
| `challenges/c517_ecdsa_minerva_bitlength_timing_hnp.py` | `[OK] c517_ecdsa_minerva_bitlength_timing_hnp: recovered=5/5, ct_ladder_ctrl=0/5 PASS` |
| `challenges/c518_tpm_fail_ecdsa_timing_leak.py` | `[OK] c518_tpm_fail_ecdsa_timing_leak: variable loop leaked 10 leading-zero bits, fixed 256-step ladder leaks 0 PASS` |
| `challenges/c519_kyber_slash_division_timing_oracle.py` | `[OK] c519_kyber_slash_division_timing_oracle: exposed=5/5, ct_barrett_ctrl=0/5 PASS` |
| `challenges/c520_rsa_marvin_pkcs1_v15_timing_oracle.py` | `[OK] c520_rsa_marvin_pkcs1_v15_timing_oracle: verified attack/invariant and mitigation PASS` |
| `challenges/c521_aes_xts_sector_tweak_reuse_malleability.py` | `[OK] c521_aes_xts_sector_tweak_reuse_malleability: XTS snapshot splice forged ADMIN+9000 sector, per-sector AEAD tag fix rejects PASS` |
| `challenges/c522_ecdsa_secp256k1_endomorphism_glv_check.py` | `[OK] c522_ecdsa_secp256k1_endomorphism_glv_check: verified attack/invariant and mitigation PASS` |
| `challenges/c523_ed25519_zip215_cofactor_ambiguity_split.py` | `[OK] c523_ed25519_zip215_cofactor_ambiguity_split: verified attack/invariant and mitigation PASS` |
| `challenges/c524_schnorr_taproot_tweak_missing_even_y.py` | `[OK] c524_schnorr_taproot_tweak_missing_even_y: verified attack/invariant and mitigation PASS` |
| `challenges/c525_post_quantum_hybrid_combiner_downgrade.py` | `[OK] c525_post_quantum_hybrid_combiner_downgrade: naive=5/5, xwing_ctrl=0/5 PASS` |
| `challenges/c526_rsa_bleichenbacher_million_msg_interval_shrink.py` | `[OK] c526_rsa_bleichenbacher_million_msg_interval_shrink: Bleichenbacher Million-Message Interval Shrinkage verified PASS` |
| `challenges/c527_ecdsa_ladderleak_1bit_nonce_fourier.py` | `[OK] c527_ecdsa_ladderleak_1bit_nonce_fourier: ECDSA LadderLeak Sub-1-Bit Nonce Bias Fourier Recovery verified PASS` |
| `challenges/c528_chacha20_poly1305_r_clamp_verification.py` | `[OK] c528_chacha20_poly1305_r_clamp_verification: unclamped=5/5, clamped_ctrl=0/5 PASS` |
| `challenges/c529_x25519_all_zero_shared_secret_check.py` | `[OK] c529_x25519_all_zero_shared_secret_check: zero_accepted=5/5, contributory_ctrl=0/5 PASS` |
| `challenges/c530_ed448_goldilocks_cofactor_4_validation.py` | `[OK] c530_ed448_goldilocks_cofactor_4_validation: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection verified PASS` |
| `challenges/c531_secp256r1_invalid_point_infinity_bypass.py` | `[OK] c531_secp256r1_invalid_point_infinity_bypass: NIST P-256 Point-at-Infinity Public Key Verification Bypass verified PASS` |
| `challenges/c532_tls13_0rtt_replay_anti_replay_cache.py` | `[OK] c532_tls13_0rtt_early_data_replay: replayed=5/5, strike_ctrl=0/5 PASS` |
| `challenges/c533_quic_initial_packet_amplification_3x_cap.py` | `[OK] c533_quic_initial_amplification_cap: amplified=5/5, capped_ctrl=0/5 PASS` |
| `challenges/c534_dtls_cookie_exchange_stateless_dos.py` | `[OK] c534_dtls_cookie_exchange_stateless_dos: DTLS 1.3 Stateless HelloRetryRequest Cookie DoS Protection verified PASS` |
| `challenges/c535_http3_qpack_compression_breach_sidechannel.py` | `[OK] c535_http3_qpack_compression_oracle: leaks=5/5, padded_ctrl=0/5 PASS` |
| `challenges/c536_grpc_mtls_missing_san_uri_verification.py` | `[OK] c536_grpc_mtls_missing_san_uri_verification: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c537_ocsp_stapling_expired_response_replay.py` | `[OK] c537_ocsp_stapling_expired_response_replay: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c538_crl_missing_crl_number_rollback.py` | `[OK] c538_crl_missing_crl_number_rollback: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c539_ct_gossip_split_view_sth_equivocation.py` | `[OK] c539_ct_gossip_split_view_sth_equivocation: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c540_sigstore_fulcio_rekor_missing_inclusion.py` | `[OK] c540_sigstore_fulcio_rekor_inclusion_bypass: unlogged=5/5, rekor_ctrl=0/5 PASS` |
| `challenges/c541_tuf_freeze_attack_missing_timestamp_exp.py` | `[OK] c541_tuf_freeze_attack_missing_timestamp_exp: freeze=5/5, expiry_ctrl=0/5 PASS` |
| `challenges/c542_tuf_mix_and_match_snapshot_mismatch.py` | `[OK] c542_tuf_mix_and_match_snapshot_mismatch: mix=5/5, snapshot_ctrl=0/5 PASS` |
| `challenges/c543_slsa_provenance_unpinned_builder_id.py` | `[OK] c543_slsa_provenance_unpinned_builder_id: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c544_cosign_keyless_missing_oidc_issuer_pin.py` | `[OK] c544_cosign_keyless_missing_oidc_issuer_pin: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c545_hsm_pkcs11_cka_extractable_wrap_leak.py` | `[OK] c545_hsm_pkcs11_cka_extractable_wrap_leak: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c546_sgx_enclave_missing_mrenclave_check.py` | `[OK] c546_sgx_enclave_missing_mrenclave_check: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c547_amd_sev_snp_missing_tcb_version_check.py` | `[OK] c547_amd_sev_snp_missing_tcb_version_check: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c548_smartcard_emv_pin_verify_mitm_bypass.py` | `[OK] c548_smartcard_emv_pin_verify_mitm_bypass: unauth=5/5, arqc_ctrl=0/5 PASS` |
| `challenges/c549_bluetooth_ble_knob_entropy_downgrade.py` | `[OK] c549_bluetooth_ble_knob_entropy_downgrade: Bluetooth KNOB (CVE-2019-9506) 1-Byte Key-Entropy Negotiation Downgrade verified PASS` |
| `challenges/c550_milestone_integrity_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c551_wpa3_dragonblood_timing_sidechannel.py` | `[OK] c551_wpa3_dragonblood_timing_cache_sidechannel: var_leaks=5/5, ct_swu_ctrl=0/5 PASS` |
| `challenges/c552_wpa2_krack_ptk_nonce_reinstall_zero.py` | `[OK] c552_wpa2_krack_key_reinstallation: resets=5/5, guarded_ctrl=0/5 PASS` |
| `challenges/c553_macsec_pn_exhaustion_sak_rotation.py` | `[OK] c553_macsec_pn_exhaustion_sak_rotation: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c554_ipsec_ikev2_null_auth_downgrade.py` | `[OK] c554_ipsec_ikev2_null_auth_downgrade: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c555_bgpsec_rpki_roa_missing_maxlength.py` | `[OK] c555_bgpsec_rpki_roa_missing_maxlength: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c556_tor_onion_v3_key_blinding_unlinkability.py` | `[OK] c556_tor_onion_v3_key_blinding_unlinkability: Tor v3 Onion Service Periodic Key Blinding Unlinkability verified PASS` |
| `challenges/c557_zcash_sapling_diversified_base_check.py` | `[OK] c557_zcash_sapling_diversified_base_check: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c558_monero_bulletproof_plus_transcript_sep.py` | `[OK] c558_monero_bulletproof_plus_transcript_sep: unsep=5/5, domain_ctrl=0/5 PASS` |
| `challenges/c559_ethereum_ecrecover_zero_address_bypass.py` | `[OK] c559_ethereum_ecrecover_zero_address_bypass: Ethereum `ecrecover` Returning `0x0` Address Bypass verified PASS` |
| `challenges/c560_eip712_missing_chainid_cross_chain_replay.py` | `[OK] c560_eip712_missing_chainid_cross_chain_replay: replayed=5/5, chainid_ctrl=0/5 PASS` |
| `challenges/c561_erc2612_permit_missing_nonce_replay.py` | `[OK] c561_erc2612_permit_missing_nonce_replay: ERC-2612 `permit()` Missing Nonce Increment Replay verified PASS` |
| `challenges/c562_solana_ed25519_sysvar_missing_program_id.py` | `[OK] c562_solana_ed25519_sysvar_missing_program_id: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c563_cosmos_ibc_light_client_untrusted_header.py` | `[OK] c563_cosmos_ibc_light_client_untrusted_header: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c564_starknet_cairo_pedersen_shift_point.py` | `[OK] c564_starknet_cairo_pedersen_shift_point: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding verified PASS` |
| `challenges/c565_circom_eddsa_babyjubjub_cofactor_8.py` | `[OK] c565_circom_eddsa_babyjubjub_cofactor_8: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA verified PASS` |
| `challenges/c566_halo2_ipa_missing_blind_zero_knowledge.py` | `[OK] c566_halo2_ipa_missing_blind_zero_knowledge: unblinded=5/5, blinded_ctrl=0/5 PASS` |
| `challenges/c567_nova_folding_missing_cross_term_commit.py` | `[OK] c567_nova_folding_missing_cross_term_commit: forged=5/5, bound_ctrl=0/5 PASS` |
| `challenges/c568_groth16_malleability_r_s_rescaling.py` | `[OK] c568_groth16_malleability_r_s_rescaling: Groth16 Proof Malleability via `(A*alpha, B/alpha)` Rescaling verified PASS` |
| `challenges/c569_plonk_permutation_copy_constraint_missing.py` | `[OK] c569_plonk_permutation_copy_constraint_missing: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c570_lookup_plookup_missing_table_commitment.py` | `[OK] c570_lookup_plookup_missing_table_commitment: unpinned=5/5, pinned_ctrl=0/5 PASS` |
| `challenges/c571_dilithium_mldsa_hint_weight_overflow.py` | `[OK] c571_dilithium_mldsa_hint_weight_overflow: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c572_falcon_ffsampling_floating_point_drift.py` | `[OK] c572_falcon_ffsampling_floating_point_drift: Falcon NTRU Signature Cross-Platform IEEE-754 Rounding Drift verified PASS` |
| `challenges/c573_sphincs_slh_dsa_fors_few_time_reuse.py` | `[OK] c573_sphincs_slh_dsa_fors_few_time_reuse: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c574_xmss_stateful_ots_index_rollback_vm.py` | `[OK] c574_xmss_stateful_ots_index_rollback_vm: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c575_classic_mceliece_goppa_support_leak.py` | `[OK] c575_classic_mceliece_goppa_support_leak: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c576_hqc_decryption_failure_amplification.py` | `[OK] c576_hqc_decryption_failure_amplification: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c577_sqisign_isogeny_backtracking_leak.py` | `[OK] c577_sqisign_isogeny_backtracking_leak: leaked=5/5, canonical_ctrl=0/5 PASS` |
| `challenges/c578_fhe_tfhe_bootstrapping_lut_noise.py` | `[OK] c578_fhe_tfhe_bootstrapping_lut_noise: errors=5/5, bounded_ctrl=0/5 PASS` |
| `challenges/c579_mpc_spdz_missing_mac_check_active_cheat.py` | `[OK] c579_mpc_spdz_missing_mac_check_active_cheat: unchecked=5/5, mac_ctrl=0/5 PASS` |
| `challenges/c580_garbled_circuits_free_xor_delta_lsb.py` | `[OK] c580_garbled_circuits_free_xor_delta_lsb: Yao Garbled Circuits Free-XOR Global `Delta` LSB=1 Requirement verified PASS` |
| `challenges/c581_oblivious_ram_path_oram_stash_overflow.py` | `[OK] c581_oblivious_ram_path_oram_stash_overflow: early_leaks=5/5, ct_scan_ctrl=0/5 PASS` |
| `challenges/c582_differential_privacy_laplace_float_snap.py` | `[OK] c582_differential_privacy_laplace_float_snap: float_drift=5/5, discrete_ctrl=0/5 PASS` |
| `challenges/c583_federated_learning_gradient_inversion_dlg.py` | `[OK] c583_federated_learning_gradient_inversion_dlg: inverted=5/5, secagg_ctrl=0/5 PASS` |
| `challenges/c584_blind_ecdsa_ros_concurrent_sessions.py` | `[OK] c584_blind_ecdsa_ros_concurrent_sessions: Blind Schnorr / Okamoto-Schnorr ROS Attack (Concurrent Sessions) verified PASS` |
| `challenges/c585_vdf_wesolowski_small_order_element_forgery.py` | `[OK] c585_vdf_wesolowski_small_order_element_forgery: forged=5/5, guarded_ctrl=0/5 PASS` |
| `challenges/c586_accumulators_rsa_missing_coprime_poe.py` | `[OK] c586_accumulators_rsa_missing_coprime_poe: RSA Cryptographic Accumulator Missing Proof-of-Exponentiation Check verified PASS` |
| `challenges/c587_verifiable_encryption_missing_dleq_binding.py` | `[OK] c587_verifiable_encryption_missing_dleq_binding: unbound=5/5, dleq_ctrl=0/5 PASS` |
| `challenges/c588_group_signature_revocation_list_bypass.py` | `[OK] c588_group_signature_revocation_list_bypass: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c589_attribute_based_encryption_collusion_test.py` | `[OK] c589_attribute_based_encryption_collusion_test: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c590_proxy_reencryption_bidirectional_abuse.py` | `[OK] c590_proxy_reencryption_bidirectional_abuse: reversed=5/5, unidir_ctrl=0/5 PASS` |
| `challenges/c591_timelock_puzzle_rsw_missing_phi_wipe.py` | `[OK] c591_timelock_puzzle_rsw_missing_phi_wipe: bypassed=5/5, wiped_ctrl=0/5 PASS` |
| `challenges/c592_commit_reveal_front_running_missing_salt.py` | `[OK] c592_commit_reveal_front_running_missing_salt: unsalted=5/5, salted_ctrl=0/5 PASS` |
| `challenges/c593_sealed_bid_auction_missing_deposit_abort.py` | `[OK] c593_sealed_bid_auction_missing_deposit_abort: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c594_randomness_beacon_last_revealer_bias.py` | `[OK] c594_randomness_beacon_last_revealer_bias: biased=5/5, vrf_ctrl=0/5 PASS` |
| `challenges/c595_threshold_bls_dkg_missing_complaint_phase.py` | `[OK] c595_threshold_bls_dkg_missing_complaint_phase: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c596_secret_sharing_proactive_refresh_zero_poly.py` | `[OK] c596_secret_sharing_proactive_refresh_zero_poly: Proactive Secret Sharing Non-Zero Constant-Term Refresh Bug verified PASS` |
| `challenges/c597_hw_aes_cache_evict_reload_t_table.py` | `[OK] c597_hw_aes_cache_evict_reload_t_table: cache_leaks=5/5, ct_simd_ctrl=0/5 PASS` |
| `challenges/c598_spectre_v1_bounds_check_bypass_mask.py` | `[OK] c598_spectre_v1_bounds_check_bypass_mask: Spectre-v1 Speculative Bounds-Check Bypass vs. Constant-Time Index Masking verified PASS` |
| `challenges/c599_quantum_shor_period_finding_modular_order.py` | `[OK] c599_quantum_shor_period_finding_modular_order: factored=5/5, prime_ctrl=0/5 PASS` |
| `challenges/c600_sexcentennial_milestone_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c601_zk_r1cs_underconstrained_num2bits_alias.py` | `[OK] c601_zk_r1cs_underconstrained_num2bits_alias: x=3 aliased as x+p=254 in 8-bit Num2Bits; Num2Bits_strict rejects PASS` |
| `challenges/c602_zk_fri_low_degree_proximity_gap_forgery.py` | `[OK] c602_zk_fri_low_degree_proximity_gap_forgery: deg-5 poly folded to deg-0 under fixed alpha=42; Fiat-Shamir alpha=6752 exposes deg-2 PASS` |
| `challenges/c603_zk_stark_air_missing_boundary_constraint.py` | `[OK] c603_zk_stark_air_missing_boundary_constraint: forged output 2324 (true=987) accepted without boundary check; full AIR rejects PASS` |
| `challenges/c604_zk_logup_multiplicity_overflow_soundness.py` | `[OK] c604_zk_logup_multiplicity_overflow_soundness: 101 copies of bogus=99 cancelled mod 101 in LogUp grand-sum; witness_len < p guard rejects PASS` |
| `challenges/c605_zk_recursive_snark_frozen_heart_fiat_shamir.py` | `[OK] c605_zk_recursive_snark_frozen_heart_fiat_shamir: proof replayed across forged pub_in when omitted from transcript; full VK||pub_in||R Fiat-Shamir rejects PASS` |
| `challenges/c606_pqc_uov_kipnis_shamir_oil_subspace_attack.py` | `[OK] c606_pqc_uov_kipnis_shamir_oil_subspace_attack: 8x8 balanced OV (v=4, o=4) over F_251 confirmed 4D invariant oil subspace rank([O|M*O])=4; random control >4 PASS` |
| `challenges/c607_pqc_ntru_overstretched_subfield_norm_leak.py` | `[OK] c607_pqc_ntru_overstretched_subfield_norm_leak: Z_q[x]/(x^4+1) subfield norm + Gauss 2D recovered exact (nf, ng)=(1, 1) mod q=1000003 PASS` |
| `challenges/c608_pqc_rlwe_non_spherical_error_bias_distinguisher.py` | `[OK] c608_pqc_rlwe_non_spherical_error_bias_distinguisher: biased_mean=1.498 vs CBD_2 mean=-0.003 over m=400 samples PASS` |
| `challenges/c609_quantum_simon_even_mansour_period_recovery.py` | `[OK] c609_quantum_simon_even_mansour_period_recovery: recovered 16-bit Even-Mansour keys (k1=0xbeef, k2=0xcafe) in 15 Simon queries PASS` |
| `challenges/c610_pqc_qrom_fiat_shamir_rewinding_trapdoor.py` | `[OK] c610_pqc_qrom_fiat_shamir_rewinding_trapdoor: non-binding commitment equivocated across distinct openings; full SHA-256 collapsing commitment binds PASS` |
| `challenges/c611_asn1_ber_vs_der_signature_malleability.py` | `[OK] c611_asn1_ber_vs_der_signature_malleability: redundant-0x00 BER sig (13B vs 12B DER) accepted by lax parser; strict DER rejects PASS` |
| `challenges/c612_x509_name_constraints_san_cn_bypass.py` | `[OK] c612_x509_name_constraints_san_cn_bypass: rogue SAN=bank.example.com bypassed CN-only Name Constraints; RFC 5280 SAN-first check rejects PASS` |
| `challenges/c613_openpgp_efail_cfb_malleability_gadget.py` | `[OK] c613_openpgp_efail_cfb_malleability_gadget: injected 16-byte HTML gadget via CFB XOR; mandatory MDC/AEAD tag check rejects PASS` |
| `challenges/c614_dual_ec_drbg_backdoor_state_recovery.py` | `[OK] c614_dual_ec_drbg_backdoor_state_recovery: trapdoor e=31337 recovered exact next state s1=1872393824 and predicted future output r1 from single r0; Hash_DRBG mitigates PASS` |
| `challenges/c615_pkcs11_hsm_wrap_key_attribute_oracle.py` | `[OK] c615_pkcs11_hsm_wrap_key_attribute_oracle: extracted CKA_SENSITIVE master key via untrusted C_WrapKey; CKA_WRAP_WITH_TRUSTED=True blocks PASS` |
| `challenges/c616_hw_aes_dfa_piret_quisquater_last_round_fault.py` | `[OK] c616_hw_aes_dfa_piret_quisquater_last_round_fault: 2 faults narrowed 256 key bytes to unique k=0xa7; redundant-compute guard detects PASS` |
| `challenges/c617_hw_ed25519_deterministic_nonce_fault_recovery.py` | `[OK] c617_hw_ed25519_deterministic_nonce_fault_recovery: single fault on h recovered exact Ed25519 scalar a=77712345; verify-after-sign blocks PASS` |
| `challenges/c618_hw_hertzbleed_dvfs_frequency_throttling_leak.py` | `[OK] c618_hw_hertzbleed_dvfs_frequency_throttling_leak: DVFS leaked HW via timing (t_low=2509.4ns vs t_high=2841.0ns); dual-rail constant HW=32 mitigates PASS` |
| `challenges/c619_hw_masked_b2a_glitch_probing_leak.py` | `[OK] c619_hw_masked_b2a_glitch_probing_leak: combinational glitch leaked secret 100/100; registered DOM barrier leaked 0/100 PASS` |
| `challenges/c620_hw_second_order_cpa_masked_aes_sbox.py` | `[OK] c620_hw_second_order_cpa_masked_aes_sbox: 1st-order CPA failed (r=0.023), 2nd-order CPA recovered k=0x5a (r=0.368) PASS` |
| `challenges/c621_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py` | `[OK] c621_mpc_threshold_ecdsa_bitforge_paillier_range_omission: CRT over 5 small Paillier factors recovered exact share x=987654321; fac-proof guard rejects PASS` |
| `challenges/c622_mpc_frost_musig2_rogue_key_aggregation_attack.py` | `[OK] c622_mpc_frost_musig2_rogue_key_aggregation_attack: rogue key X2=g^d*X1^-1 cancelled victim in naive multisig; MuSig2 KeyAgg coefficients a_i=H(L||X_i) block PASS` |
| `challenges/c623_fhe_ckks_ind_cpad_approximate_key_recovery.py` | `[OK] c623_fhe_ckks_ind_cpad_approximate_key_recovery: recovered all 8 coefficients of RLWE secret key in Z_12289[x]/(x^8+1) in 1 query; noise-flooding defeats PASS` |
| `challenges/c624_mpc_ot_chou_orlandi_malleability_check.py` | `[OK] c624_mpc_ot_chou_orlandi_malleability_check: B=1 collapsed OT key k0=H(1); prime-order subgroup check (1<B<p, B^q==1) rejects PASS` |
| `challenges/c625_mpc_psi_ca_malicious_receiver_size_probe.py` | `[OK] c625_mpc_psi_ca_malicious_receiver_size_probe: 50x duplicate probe amplified PSI-CA count to 50; deduplicated set-intersection caps at 1 PASS` |
| `challenges/c626_e2ee_mls_treekem_blank_node_epoch_fork.py` | `[OK] c626_e2ee_mls_treekem_blank_node_epoch_fork: forked ratchet tree produced identical epoch key without GroupContext; RFC 9420 tree_hash binding diverges keys PASS` |
| `challenges/c627_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py` | `[OK] c627_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw: naive H(ss1||ss2) collided under malleable ct1; X-Wing H(ss1||ss2||ct1||ct2||pk) enforces IND-CCA2 PASS` |
| `challenges/c628_auth_webauthn_fido2_rpid_origin_confusion.py` | `[OK] c628_auth_webauthn_fido2_rpid_origin_confusion: phishing-origin assertion bypassed challenge-only verifier; strict rpIdHash+origin+UP check rejects PASS` |
| `challenges/c629_auth_oauth2_pkce_downgrade_plain_bypass.py` | `[OK] c629_auth_oauth2_pkce_downgrade_plain_bypass: intercepted plain challenge redeemed code; mandatory S256 verifier rejects downgrade PASS` |
| `challenges/c630_auth_opaque_pake_error_oracle_enumeration.py` | `[OK] c630_auth_opaque_pake_error_oracle_enumeration: USER_NOT_FOUND leaked valid accounts; deterministic fake-envelope response eliminates enumeration PASS` |
| `challenges/c631_chain_enterprise_sso_identity_takeover.py` | `[OK] c631_chain_enterprise_sso_identity_takeover: 4-stage chain (C630->C629->C511->C628) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c632_chain_pki_tls_downgrade_replay.py` | `[OK] c632_chain_pki_tls_downgrade_replay: 3-stage chain (C612->C526->C532) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c633_chain_silicon_to_hsm_key_extraction.py` | `[OK] c633_chain_silicon_to_hsm_key_extraction: 3-stage chain (C618->C617->C615) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c634_chain_zk_rollup_l2_bridge_drain.py` | `[OK] c634_chain_zk_rollup_l2_bridge_drain: 4-stage chain (C601->C605->C603->C560) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c635_chain_threshold_custody_wallet_drain.py` | `[OK] c635_chain_threshold_custody_wallet_drain: 3-stage chain (C621->C622->C611) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c636_chain_e2ee_group_messaging_silent_wiretap.py` | `[OK] c636_chain_e2ee_group_messaging_silent_wiretap: 3-stage chain (C627->C626->C449) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c637_chain_kleptographic_rng_pqc_compromise.py` | `[OK] c637_chain_kleptographic_rng_pqc_compromise: 3-stage chain (C614->C608->C606) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c638_chain_encrypted_mail_storage_exfiltration.py` | `[OK] c638_chain_encrypted_mail_storage_exfiltration: 3-stage chain (C613->C351->C515) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c639_chain_classic_rsa_key_recovery_forgery.py` | `[OK] c639_chain_classic_rsa_key_recovery_forgery: 4-stage chain (C14->C9->C23->C18) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c640_chain_classic_ecdsa_nonce_to_wallet.py` | `[OK] c640_chain_classic_ecdsa_nonce_to_wallet: 3-stage chain (C21/C28->C6->C36) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c641_chain_classic_aead_mac_collapse.py` | `[OK] c641_chain_classic_aead_mac_collapse: 4-stage chain (C22->C17->C35->C43) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c642_chain_classic_dh_subgroup_ssh_hijack.py` | `[OK] c642_chain_classic_dh_subgroup_ssh_hijack: 3-stage chain (C15->C38/C16->C280) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c643_chain_classic_lattice_coppersmith_exposure.py` | `[OK] c643_chain_classic_lattice_coppersmith_exposure: 3-stage chain (C4->C20->C30) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c644_chain_classic_sidechannel_to_ecdsa_key.py` | `[OK] c644_chain_classic_sidechannel_to_ecdsa_key: 3-stage chain (C27->C11->C284) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c645_chain_web_jwt_cose_kerberos_escalation.py` | `[OK] c645_chain_web_jwt_cose_kerberos_escalation: 4-stage chain (C440->C450->C376->C511) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c646_chain_aead_stream_compression_oracle.py` | `[OK] c646_chain_aead_stream_compression_oracle: 4-stage chain (C319->C396->C535->C533) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c647_chain_supply_chain_sigstore_tuf_takeover.py` | `[OK] c647_chain_supply_chain_sigstore_tuf_takeover: 3-stage chain (C540->C541->C542) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c648_chain_wireless_ble_wpa_emv_downgrade.py` | `[OK] c648_chain_wireless_ble_wpa_emv_downgrade: 4-stage chain (C548->C549->C551->C552) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c649_chain_web3_ecrecover_permit_groth16_exploit.py` | `[OK] c649_chain_web3_ecrecover_permit_groth16_exploit: 4-stage chain (C559->C561->C568->C570) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c650_chain_ai_dp_mpc_beacon_manipulation.py` | `[OK] c650_chain_ai_dp_mpc_beacon_manipulation: 4-stage chain (C579->C582->C583->C594) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c651_hw_tee_sgx_sev_attestation_quote_replay.py` | `[OK] c651_hw_tee_sgx_sev_attestation_quote_replay: captured TEE quote replayed across sessions without nonce check; report_data==SHA256(nonce) rejects PASS` |
| `challenges/c652_hw_tee_cipherleaks_deterministic_aes_xts_leak.py` | `[OK] c652_hw_tee_cipherleaks_deterministic_aes_xts_leak: deterministic GPA encryption leaked plaintext equality (c1==c2!=c3); per-write randomized tweak hides PASS` |
| `challenges/c653_pqc_mceliece_gjs_reaction_decoding_failure.py` | `[OK] c653_pqc_mceliece_gjs_reaction_decoding_failure: GJS reaction oracle recovered exact secret distances [3, 7, 11]; negligible-DFR FO-KEM leaks none PASS` |
| `challenges/c654_pqc_sidh_castryck_decru_torsion_hint_leak.py` | `[OK] c654_pqc_sidh_castryck_decru_torsion_hint_leak: auxiliary torsion hint leaked exact secret key k=13; torsion-free PQC omits hint PASS` |
| `challenges/c655_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py` | `[OK] c655_zk_kzg_trusted_setup_toxic_waste_tau_forgery: degree-6 KZG SRS verified honest opening & forged y_fake=554604360 (true=554603023) via leaked tau PASS` |
| `challenges/c656_zk_hypernova_folding_missing_slack_error_term.py` | `[OK] c656_zk_hypernova_folding_missing_slack_error_term: forged E'=28 hid invalid folded witness; strict E'==E1+r*T+r^2*E2 (9986) rejects PASS` |
| `challenges/c657_cloud_kms_envelope_confused_deputy_aad.py` | `[OK] c657_cloud_kms_envelope_confused_deputy_aad: Tenant B decrypted Tenant A ciphertext without EncryptionContext; tenant-bound AAD rejects PASS` |
| `challenges/c658_auth_saml_xml_signature_wrapping_xsw.py` | `[OK] c658_auth_saml_xml_signature_wrapping_xsw: prepended unsigned admin assertion escalated in XSW-vulnerable SP; DOM-node-bound verifier returns alice PASS` |
| `challenges/c659_provenance_c2pa_metadata_stripping_rebinding.py` | `[OK] c659_provenance_c2pa_metadata_stripping_rebinding: transplanted C2PA manifest bypassed sig-only verifier; hard-binding SHA-256 asset check rejects PASS` |
| `challenges/c660_ct_compiler_cmov_to_jcc_value_barrier.py` | `[OK] c660_ct_compiler_cmov_to_jcc_value_barrier: verified 28 compiled scalar c_ct_* symbols in libcrypto_kernels.so contain 0 jcc PASS` |
| `challenges/c661_wycheproof_ecdsa_p256_strict_der.py` | `[OK] c661_wycheproof_ecdsa_p256_strict_der: OpenSSL accepted valid DER and rejected trailing-garbage & (0,0) PASS` |
| `challenges/c662_wycheproof_aes_gcm_edge_cases.py` | `[OK] c662_wycheproof_aes_gcm_edge_cases: OpenSSL AES-256-GCM passed empty-PT, tag-flip, AAD-mismatch & 0-IV checks PASS` |
| `challenges/c663_wycheproof_x25519_low_order_points.py` | `[OK] c663_wycheproof_x25519_low_order_points: OpenSSL X25519 rejected 3/3 low-order points and accepted valid peer PASS` |
| `challenges/c664_rfc5869_hkdf_sha256_test_vector.py` | `[OK] c664_rfc5869_hkdf_sha256_test_vector: OpenSSL HKDF-SHA256 matched RFC 5869 A.1 byte-for-byte PASS` |
| `challenges/c665_wycheproof_chacha20_poly1305_rfc8439.py` | `[OK] c665_wycheproof_chacha20_poly1305_rfc8439: OpenSSL matched RFC 8439 2.8.2 tag & rejected tampered tag PASS` |
| `challenges/c666_wycheproof_ed25519_rfc8032_conformance.py` | `[OK] c666_wycheproof_ed25519_rfc8032_conformance: OpenSSL Ed25519 matched RFC 8032 §7.1 & rejected tamper PASS` |
| `challenges/c667_wycheproof_rsa_pss_sha256_conformance.py` | `[OK] c667_wycheproof_rsa_pss_sha256_conformance: OpenSSL RSA-2048 PSS-SHA256 verified & rejected tamper PASS` |
| `challenges/c668_wycheproof_rsa_oaep_sha256_conformance.py` | `[OK] c668_wycheproof_rsa_oaep_sha256_conformance: OpenSSL RSA-2048 OAEP-SHA256 verified & rejected flip PASS` |
| `challenges/c669_rfc7914_scrypt_kdf_conformance.py` | `[OK] c669_rfc7914_scrypt_kdf_conformance: OpenSSL Scrypt matched RFC 7914 §12 vector 1 byte-for-byte PASS` |
| `challenges/c670_rfc6070_pbkdf2_hmac_sha1_conformance.py` | `[OK] c670_rfc6070_pbkdf2_hmac_sha1_conformance: hashlib PBKDF2-HMAC-SHA1 matched RFC 6070 §2 byte-for-byte PASS` |
| `challenges/c671_rfc7748_x448_conformance.py` | `[OK] c671_rfc7748_x448_conformance: OpenSSL X448 matched DH agreement & rejected all-zero point PASS` |
| `challenges/c672_rfc8032_ed448_conformance.py` | `[OK] c672_rfc8032_ed448_conformance: OpenSSL Ed448 verified signature & rejected 1-bit tamper PASS` |
| `challenges/c673_wycheproof_aes_ccm_conformance.py` | `[OK] c673_wycheproof_aes_ccm_conformance: OpenSSL AES-128-CCM verified & rejected AAD mismatch PASS` |
| `challenges/c674_wycheproof_aes_ocb3_conformance.py` | `[OK] c674_wycheproof_aes_ocb3_conformance: OpenSSL AES-128-OCB3 verified & rejected tag flip PASS` |
| `challenges/c675_wycheproof_aes_gcmsiv_conformance.py` | `[OK] c675_wycheproof_aes_gcmsiv_conformance: OpenSSL AES-256-GCM-SIV verified & rejected tag flip PASS` |
| `challenges/c676_fips202_sha3_shake256_conformance.py` | `[OK] c676_fips202_sha3_shake256_conformance: SHA3-256 & SHAKE256 matched NIST FIPS 202 empty vectors PASS` |
| `challenges/c677_rfc7693_blake2b_blake2s_conformance.py` | `[OK] c677_rfc7693_blake2b_blake2s_conformance: BLAKE2b & BLAKE2s matched RFC 7693 'abc' vectors PASS` |
| `challenges/c678_rfc4231_hmac_sha256_conformance.py` | `[OK] c678_rfc4231_hmac_sha256_conformance: HMAC-SHA256 matched RFC 4231 Test Case 1 byte-for-byte PASS` |
| `challenges/c679_rfc4493_aes_cmac_conformance.py` | `[OK] c679_rfc4493_aes_cmac_conformance: OpenSSL AES-128-CMAC matched RFC 4493 Example 1 byte-for-byte PASS` |
| `challenges/c680_rfc3394_aes_keywrap_conformance.py` | `[OK] c680_rfc3394_aes_keywrap_conformance: OpenSSL AES-128 Key Wrap matched RFC 3394 §4.1 byte-for-byte PASS` |
| `challenges/c681_acme_http01_domain_validation_hijack.py` | `[OK] c681_acme_http01_domain_validation_hijack: 1/4 BGP-hijacked vantage bypassed single-CA check; MPIC quorum=3 rejects PASS` |
| `challenges/c682_dnssec_nsec3_zone_walking_offline_crack.py` | `[OK] c682_dnssec_nsec3_zone_walking_offline_crack: cracked NSEC3 owner offline from dictionary; keyed NSEC5 prevents PASS` |
| `challenges/c683_ocsp_stapling_must_staple_soft_fail.py` | `[OK] c683_ocsp_stapling_must_staple_soft_fail: dropped OCSP bypassed soft-fail; Must-Staple hard-fails PASS` |
| `challenges/c684_ct_log_missing_sct_split_view_attack.py` | `[OK] c684_ct_log_missing_sct_split_view_attack: rejected <2 distinct CT log operators; accepted >=2 diverse SCTs PASS` |
| `challenges/c685_bft_consensus_equivocation_slashing_proof.py` | `[OK] c685_bft_consensus_equivocation_slashing_proof: detected conflicting (h=100,r=1) votes; honest height progression clean PASS` |
| `challenges/c686_vrf_ecvrf_uniqueness_determinism_check.py` | `[OK] c686_vrf_ecvrf_uniqueness_determinism_check: ECVRF deterministic uniqueness verified across identical & distinct inputs PASS` |
| `challenges/c687_hpke_rfc9180_export_context_binding.py` | `[OK] c687_hpke_rfc9180_export_context_binding: empty context collided keys; domain-separated exporter_context isolates PASS` |
| `challenges/c688_noise_protocol_ik_kci_ephemeral_binding.py` | `[OK] c688_noise_protocol_ik_kci_ephemeral_binding: ee||es||se Noise IK transcript separates from static-only KCI key PASS` |
| `challenges/c689_wireguard_cookie_mac2_under_load_dos.py` | `[OK] c689_wireguard_cookie_mac2_under_load_dos: rejected spoofed/missing MAC2 under load; accepted IP-bound MAC2 PASS` |
| `challenges/c690_ssh_ca_missing_principals_wildcard_bypass.py` | `[OK] c690_ssh_ca_missing_principals_wildcard_bypass: empty principals matched root in lax check; strict allowlist rejects PASS` |
| `challenges/c691_tpm2_pcr_extend_order_sensitivity.py` | `[OK] c691_tpm2_pcr_extend_order_sensitivity: verified TPM 2.0 PCR_Extend non-commutativity (AB != BA) PASS` |
| `challenges/c692_fido2_signcount_cloned_authenticator_detect.py` | `[OK] c692_fido2_signcount_cloned_authenticator_detect: rejected non-increasing signCount (42<=42, 17<=42); accepted 43>42 PASS` |
| `challenges/c693_hsm_zeroize_tamper_mesh_key_destruction.py` | `[OK] c693_hsm_zeroize_tamper_mesh_key_destruction: C++20 c_ct_secure_zeroize wiped 64-byte CSP to all-zero PASS` |
| `challenges/c694_pqc_hybrid_tls_downgrade_binder.py` | `[OK] c694_pqc_hybrid_tls_downgrade_binder: Finished MAC mismatch detects X25519MLKEM768 -> X25519 downgrade PASS` |
| `challenges/c695_zk_lasso_jolt_table_decomposition_check.py` | `[OK] c695_zk_lasso_jolt_table_decomposition_check: 16-bit XOR subtable recombination 0x7411 verified PASS` |
| `challenges/c696_zk_plonk_permutation_grand_product_check.py` | `[OK] c696_zk_plonk_permutation_grand_product_check: valid copy-constraint Z==1; violated wire yields Z!=1 PASS` |
| `challenges/c697_mpc_beaver_triple_reuse_leak.py` | `[OK] c697_mpc_beaver_triple_reuse_leak: reused Beaver triple leaked exact x2-x1; fresh triple hides PASS` |
| `challenges/c698_fhe_bgv_modulus_switching_noise_scale.py` | `[OK] c698_fhe_bgv_modulus_switching_noise_scale: noise scaled 40->4 preserving m=3 mod 7 PASS` |
| `challenges/c699_ct_aes_ni_vs_table_timing_invariant.py` | `[OK] c699_ct_aes_ni_vs_table_timing_invariant: C++20 CT GF(2^8) mul matched FIPS-197 vectors PASS` |
| `challenges/c700_septingentennial_milestone_gate.py` | `[FAIL] AssertionError: RESULTS.json check failed: rows=1508, fails=5` |
| `challenges/c701_mlkem_fo_implicit_rejection.py` | `[FAIL] RuntimeError: C701 requires kyber-py (ML_KEM_768)` |
| `challenges/c702_frost_nonce_reuse.py` | `[OK] C702 FROST (RFC 9591 KAT + Schnorr verify): 5/5 shares recovered, fresh-nonce control=0/5 PASS` |
| `challenges/c703_plonk_lookup_boundary.py` | `[OK] C703 PlonK/Halo2 Lookup Boundary: non-boolean selector rejected PASS` |
| `challenges/c704_tee_tcb_downgrade.py` | `[OK] C704 TEE Attestation: stale TCB SVN & unbound report_data rejected PASS` |
| `challenges/c705_hybrid_pqc_tls_downgrade.py` | `[OK] C705 Hybrid PQC-TLS Downgrade: stripped PQ key-share rejected PASS` |
| `challenges/c706_fhe_noise_flooding.py` | `[OK] C706 FHE Noise Flooding: undersized smudging noise rejected PASS` |
| `challenges/c707_webauthn_uv_rpid.py` | `[OK] C707 WebAuthn (W3C 37B authenticatorData + P-256 ECDSA + UV/rpIdHash guard): PASS` |
| `challenges/c708_mcp_agent_token_replay.py` | `[OK] C708 MCP Agent Token Replay: cross-audience & replayed jti rejected PASS` |
| `challenges/c709_zk_fiat_shamir_transcript_omission.py` | `[OK] C709 ZK Fiat-Shamir Transcript: public-input binding enforced PASS` |
| `challenges/c710_dilithium_acvp_keygen_conformance.py` | `[FAIL] RuntimeError: C710 requires dilithium-py (ML_DSA_44/65/87)` |
| `challenges/c711_oauth2_dpop_token_binding.py` | `[OK] C711 OAuth2 DPoP (RFC 9449 Fig.2 ES256 + Sec.6.1 jkt): verified & replay/binding guards PASS` |
| `challenges/c712_cose_cbor_duplicate_key.py` | `[OK] C712 COSE/CBOR (RFC 9052 C.2.1 binary vector + RFC 8949 duplicate-key rejection): PASS` |
| `challenges/c713_aes_masked_glitch_cpa.py` | `[OK] C713 Masked AES Glitch+CPA: glitched_recovered=5/5, dual_rail_guarded=0/5 PASS` |
| `challenges/c714_kzg_trusted_setup_tau_leak.py` | `[OK] C714 KZG Toxic-Waste Forgery: leaked_tau_forged=5/5, mpc_ceremony_ctrl=0/5 PASS` |
| `challenges/c715_hpke_nonce_reuse_export.py` | `[OK] C715 HPKE (RFC 9180 A.1.1 5/5 AEAD vectors + sequence wraparound guard): PASS` |
| `challenges/c716_c2pa_provenance_manifest_strip.py` | `[OK] C716 C2PA Hard-Binding: stripped manifest & tampered asset rejected PASS` |
| `challenges/c717_slh_dsa_wots_fault.py` | `[OK] C717 SLH-DSA WOTS+ Fault Grafting: forged=5/5, guarded_single_sig_ctrl=0/5 PASS` |
| `challenges/c718_falcon_gaussian_sampler_timing.py` | `[OK] C718 Falcon 72-bit RCDT: 2038 probes matched, early-exit 1..18 step leak vs 18-step CT scan PASS` |
| `challenges/c719_frodokem_decryption_failure_oracle.py` | `[OK] C719 FrodoKEM Failure-Oracle Reaction: recovered=5/5, fo_implicit_ctrl=0/5 PASS` |
| `challenges/c720_hqc_decryption_failure_oracle.py` | `[OK] C720 HQC Decryption Failure: CT re-encryption check PASS` |
| `challenges/c721_mlkem_eta_noise_reuse.py` | `[OK] C721 ML-KEM Noise Reuse: distinct PRF domain-separation nonces PASS` |
| `challenges/c722_xmss_stateful_index_reuse.py` | `[OK] C722 XMSS Index-Reuse Forgery: reused_forged=5/5, monotonic_ctrl=0/5 PASS` |
| `challenges/c723_bike_qc_mdpc_decoding_failure.py` | `[OK] C723 BIKE QC-MDPC: fixed-iteration CT decoding PASS` |
| `challenges/c724_ntru_prime_round_trip_check.py` | `[OK] C724 NTRU Prime Round-Trip: CT re-encryption verification PASS` |
| `challenges/c725_nova_ivc_folding_soundness.py` | `[OK] C725 Nova IVC Folding: relaxed R1CS cross-term binding PASS` |
| `challenges/c726_plonk_permutation_boundary.py` | `[OK] C726 PlonK Permutation: grand-product boundary Z(0)==Z(n)==1 PASS` |
| `challenges/c727_stark_fri_grinding.py` | `[OK] C727 PASS: FRI soundness secure=106b (>=100), under-queried=30b (<80)` |
| `challenges/c728_circom_div_zero_constraint.py` | `[OK] C728 Circom IsZero/Div-by-Zero: constrained inverse witness PASS` |
| `challenges/c729_zkvm_memory_alignment.py` | `[OK] C729 zkVM Memory Alignment: unaligned 32-bit guest read rejected PASS` |
| `challenges/c730_groth16_malleability.py` | `[OK] C730 Groth16 Malleability: duplicate proof-hash replay rejected PASS` |
| `challenges/c731_recursive_snark_limb_overflow.py` | `[OK] C731 Recursive SNARK Limbs: out-of-range 88-bit limb rejected PASS` |
| `challenges/c732_zk_range_alias_wraparound.py` | `[OK] C732 ZK AliasCheck: canonical < r bit-decomposition enforced PASS` |
| `challenges/c733_gg20_paillier_range_proof.py` | `[OK] C733 GG20 Paillier MtA BitForge: extracted=5/5, range_proof_ctrl=0/5 PASS` |
| `challenges/c734_threshold_eddsa_abort_bias.py` | `[OK] C734 Threshold EdDSA: pre-committed R-share binding PASS` |
| `challenges/c735_ckks_rescaling_precision_leak.py` | `[OK] C735 CKKS Rescaling Precision: undersized scale bits rejected PASS` |
| `challenges/c736_tfhe_pbs_lut_overflow.py` | `[OK] C736 TFHE PBS LUT: out-of-bounds LUT index rejected PASS` |
| `challenges/c737_mpc_beaver_triple_reuse.py` | `[OK] C737 MPC Beaver Triple Reuse: recovered=5/5, single_use_ctrl=0/5 PASS` |
| `challenges/c738_dkg_pop_rogue_key.py` | `[OK] C738 DKG PoP: rogue-key without valid PoP rejected PASS` |
| `challenges/c739_spectre_v1_secret_branch.py` | `[OK] C739 Spectre-v1 Guard: branchless index masking PASS` |
| `challenges/c740_portsmash_cache_bank_conflict.py` | `[OK] C740 PortSmash/Cache-Bank: full-table CT scan PASS` |
| `challenges/c741_ecc_em_template_attack.py` | `[OK] C741 ECC EM Template (16-class ML, 5 seeds x 200): unblinded=80.3%, blinded_chance=6.0% (expected ~6.2%) PASS` |
| `challenges/c742_rsa_crt_laser_fault_verify.py` | `[OK] C742 RSA-2048 CRT Bellcore Fault (RFC 7517 KAT + 5/5 2048-bit seeds): factored=5/5, guarded=0/5 PASS` |
| `challenges/c743_rowhammer_bitflip_key_fault.py` | `[OK] C743 Rowhammer Bit-Flip: key-schedule integrity tag rejects flip PASS` |
| `challenges/c744_dpa_second_order_mask_leak.py` | `[OK] C744 2nd-Order Centered-Product CPA: 2share_recovered=5/5, 3share_ctrl=0/5 PASS` |
| `challenges/c745_mls_epoch_fork_race.py` | `[OK] C745 MLS Epoch Fork: monotonic epoch & duplicate commit rejected PASS` |
| `challenges/c746_oidc_at_hash_omission.py` | `[OK] C746 OIDC at_hash (OIDC Core A.1 KAT + substitution/omission rejection): PASS` |
| `challenges/c747_sigstore_rekor_timestamp_bypass.py` | `[OK] C747 Sigstore Rekor Time: expired cert signing time rejected PASS` |
| `challenges/c748_tuf_freeze_mix_and_match.py` | `[OK] C748 TUF Freeze/Rollback: stale & rolled-back metadata rejected PASS` |
| `challenges/c749_saml_xsw_comment_splitting.py` | `[OK] C749 SAML CVE-2017-11427 XML Comment-Splitting (minidom firstChild vs ElementTree): PASS` |
| `challenges/c750_mcp_a2a_capability_escalation.py` | `[OK] C750 MCP/A2A Capability Guard: cross-agent escalation blocked PASS` |
| `challenges/c751_mayo_oil_subspace_guard.py` | `[OK] C751 MAYO Parameter & Subspace Guard: 4/4 NIST parameter sets verified PASS` |
| `challenges/c752_cross_syndrome_salt_guard.py` | `[OK] C752 CROSS Salt & Seed-Tree Domain Separation: verified PASS` |
| `challenges/c753_hawk_gram_norm_guard.py` | `[OK] C753 HAWK Lattice-Isomorphism Gram & Norm Guard: verified PASS` |
| `challenges/c754_faest_vole_consistency_guard.py` | `[OK] C754 FAEST AES-VOLE Consistency Verifier (FIPS 197 + GF(2^128) VOLE): PASS` |
| `challenges/c755_logup_pole_soundness_guard.py` | `[OK] C755 LogUp Pole Soundness Guard: verified PASS` |
| `challenges/c756_binius_binary_tower_guard.py` | `[OK] C756 Binius Binary-Tower Packing Guard: verified PASS` |
| `challenges/c757_hypernova_folding_degree_guard.py` | `[OK] C757 HyperNova Folding Degree & Error Guard: verified PASS` |
| `challenges/c758_riscv_zkvm_ecall_witness_guard.py` | `[OK] C758 RISC-V zkVM ecall Witness Guard: verified PASS` |
| `challenges/c759_pq3_ratchet_desync_guard.py` | `[OK] C759 PQ3 Ratchet Epoch & Desync Guard: verified PASS` |
| `challenges/c760_tls_ech_retry_configs_guard.py` | `[OK] C760 TLS ECH retry_configs Downgrade Guard: verified PASS` |
| `challenges/c761_privacypass_unlinkability_guard.py` | `[OK] C761 Privacy Pass Unlinkability Guard: verified PASS` |
| `challenges/c762_ohttp_encap_replay_guard.py` | `[OK] C762 OHTTP Encapsulated-Key Replay Guard: verified PASS` |
| `challenges/c763_gofetch_dmp_pointer_blinding_guard.py` | `[OK] C763 GoFetch/DMP Pointer Blinding & DIT Guard: verified PASS` |
| `challenges/c764_kyberslash_ct_div_guard.py` | `[OK] C764 KyberSlash Division-Free CT Compression: 3329/3329 exact PASS` |
| `challenges/c765_mldsa_rejection_bound_ct_guard.py` | `[OK] C765 ML-DSA Constant-Time ||z||_inf Norm Check: verified PASS` |
| `challenges/c766_confidential_gpu_pcie_dma_guard.py` | `[OK] C766 Confidential GPU PCIe DMA Anti-Replay (AES-256-GCM): PASS` |
| `challenges/c767_zkml_quantization_wraparound_guard.py` | `[OK] C767 zkML Quantization Wraparound Guard: verified PASS` |
| `challenges/c768_cross_chain_bridge_finality_guard.py` | `[OK] C768 Cross-Chain Bridge Finality & Domain Guard: verified PASS` |
| `challenges/c769_passkey_attestation_ca_pinning_guard.py` | `[OK] C769 Passkey FIDO2 MDS Attestation Policy Guard: verified PASS` |
| `challenges/c770_agentic_tool_delegation_attenuation_guard.py` | `[OK] C770 Agentic MCP/A2A Capability Attenuation Guard: verified PASS` |
| `challenges/c771_lms_hss_index_exhaustion_guard.py` | `[OK] C771 LMS/HSS Stateful Leaf Exhaustion Guard: verified PASS` |
| `challenges/c772_classic_mceliece_syndrome_guard.py` | `[OK] C772 Classic McEliece Syndrome & CT-Length Guard: verified PASS` |
| `challenges/c773_jolt_lasso_subtable_guard.py` | `[OK] C773 Jolt/Lasso Subtable Chunk Guard: verified PASS` |
| `challenges/c774_spartan_sumcheck_degree_guard.py` | `[OK] C774 Spartan Sum-Check Round Degree & Consistency Guard: verified PASS` |
| `challenges/c775_ultrahonk_permutation_guard.py` | `[OK] C775 UltraHonk Permutation Boundary Guard: verified PASS` |
| `challenges/c776_sev_snp_tdx_attestation_nonce_guard.py` | `[OK] C776 SEV-SNP/TDX Attestation Nonce Freshness Guard: verified PASS` |
| `challenges/c777_tpm2_quote_replay_nonce_guard.py` | `[OK] C777 TPM 2.0 Quote Nonce & PCR Binding Guard: verified PASS` |
| `challenges/c778_tee_model_weight_integrity_guard.py` | `[OK] C778 Confidential AI TEE Model-Weight Integrity Guard: verified PASS` |
| `challenges/c779_bike_qc_mdpc_ct_decoder_guard.py` | `[OK] C779 BIKE QC-MDPC Fixed-Iteration CT Decoder Guard: verified PASS` |
| `challenges/c780_hqc_fo_reencrypt_ct_guard.py` | `[OK] C780 HQC FO Constant-Time Implicit Rejection Guard: verified PASS` |
| `challenges/c781_xmss_mt_hypertree_state_guard.py` | `[OK] C781 XMSS^MT Hypertree State-Sync Guard: verified PASS` |
| `challenges/c782_sqisign_quaternion_norm_guard.py` | `[OK] C782 SQIsign Quaternion Norm & Backtracking Guard: verified PASS` |
| `challenges/c783_fndsa_falcon_ntru_norm_guard.py` | `[OK] C783 FN-DSA Falcon L2 Norm-Bound Guard: verified PASS` |
| `challenges/c784_protogalaxy_vanishing_poly_guard.py` | `[OK] C784 ProtoGalaxy Folding Degree & Vanishing Guard: verified PASS` |
| `challenges/c785_plonky3_batch_fri_domain_guard.py` | `[OK] C785 Plonky3 Batch-FRI Domain & Grinding Guard: verified PASS` |
| `challenges/c786_shplonk_multipoint_opening_guard.py` | `[OK] C786 SHPlonk Multi-Point Opening Guard: verified PASS` |
| `challenges/c787_sd_jwt_vc_sd_hash_guard.py` | `[OK] C787 SD-JWT-VC Salt & sd_hash Binding Guard: verified PASS` |
| `challenges/c788_openid4vp_nonce_aud_guard.py` | `[OK] C788 OpenID4VP Nonce & Audience Replay Guard: verified PASS` |
| `challenges/c789_signal_pqxdh_pqopk_guard.py` | `[OK] C789 Signal PQXDH One-Time PQOPK Guard: verified PASS` |
| `challenges/c790_arm_cca_realm_token_guard.py` | `[OK] C790 Arm CCA Realm Attestation Guard: verified PASS` |
| `challenges/c791_cxl3_ide_iv_monotonic_guard.py` | `[OK] C791 CXL 3.0 IDE IV-Monotonicity Guard: verified PASS` |
| `challenges/c792_confidential_ai_kv_cache_isolation.py` | `[OK] C792 Confidential AI KV-Cache Tenant Isolation Guard: verified PASS` |
| `challenges/c793_webauthn_prf_extension_domain_guard.py` | `[OK] C793 WebAuthn PRF Extension Domain-Separation Guard: verified PASS` |
| `challenges/c794_oidc_backchannel_logout_jti_guard.py` | `[OK] C794 OIDC Back-Channel Logout Guard: verified PASS` |
| `challenges/c795_ssh_pq_hybrid_sntrup761_guard.py` | `[OK] C795 SSH PQ-Hybrid KEX Policy Guard: verified PASS` |
| `challenges/c796_quic_0rtt_anti_replay_strike_guard.py` | `[OK] C796 QUIC 0-RTT Strike-Register Guard: verified PASS` |
| `challenges/c797_cosign_bundle_rekor_set_guard.py` | `[OK] C797 Cosign Bundle Rekor SET & Inclusion Guard: verified PASS` |
| `challenges/c798_kms_envelope_key_version_pin_guard.py` | `[OK] C798 Cloud KMS Envelope Key-Version & Context Guard: verified PASS` |
| `challenges/c799_mpc_ecdsa_presignature_single_use_guard.py` | `[OK] C799 Threshold ECDSA Presignature Single-Use Guard: verified PASS` |
| `challenges/c800_octingentennial_milestone_gate.py` | `[OK] c800_octingentennial_milestone_gate: files=1500 (py=1497, sage=3) PASS` |
| `challenges/c801_surface_code_syndrome_threshold_guard.py` | `[OK] C801 Surface-Code Threshold & Distance Guard: verified PASS` |
| `challenges/c802_intel_tdx_mrtd_rtmr_guard.py` | `[OK] C802 Intel TDX MRTD/RTMR Measurement Pinning Guard: verified PASS` |
| `challenges/c803_riscv_pmp_enclave_isolation_guard.py` | `[OK] C803 RISC-V PMP Enclave Memory Isolation Guard: verified PASS` |
| `challenges/c804_pcie6_flit_ide_replay_guard.py` | `[OK] C804 PCIe 6.0 Flit-Mode IDE Anti-Replay Guard: verified PASS` |
| `challenges/c805_zkml_onnx_op_completeness_guard.py` | `[OK] C805 zkML ONNX Operator Completeness Guard: verified PASS` |
| `challenges/c806_dpsgd_renyi_budget_accountant_guard.py` | `[OK] C806 DP-SGD RDP Privacy-Budget Accountant Guard: verified PASS` |
| `challenges/c807_fl_secagg_dropout_mask_guard.py` | `[OK] C807 FL Secure-Aggregation Dropout Threshold Guard: verified PASS` |
| `challenges/c808_erc4337_paymaster_malleability_guard.py` | `[OK] C808 ERC-4337 Paymaster Low-S Malleability Guard: verified PASS` |
| `challenges/c809_eip4844_kzg_blob_versioned_hash_guard.py` | `[OK] C809 EIP-4844 KZG Blob Versioned-Hash Guard: verified PASS` |
| `challenges/c810_intent_fill_proof_replay_guard.py` | `[OK] C810 Cross-Chain Intent Fill-Proof Replay Guard: verified PASS` |
| `challenges/c811_downfall_gds_avx_gather_guard.py` | `[OK] C811 Downfall/GDS AVX-Gather Mitigation Guard: verified PASS` |
| `challenges/c812_spectre_v2_retbleed_ibpb_guard.py` | `[OK] C812 Spectre-v2/Retbleed IBPB & eIBRS Guard: verified PASS` |
| `challenges/c813_zenbleed_inception_ret_guard.py` | `[OK] C813 Zenbleed/Inception RSB & SRSO Guard: verified PASS` |
| `challenges/c814_xwing_mlkem_x25519_combiner_guard.py` | `[OK] C814 X-Wing ML-KEM+X25519 Combiner Guard: verified PASS` |
| `challenges/c815_slhdsa_fors_tree_collision_guard.py` | `[OK] C815 SLH-DSA FORS Tree-Index Domain Guard: verified PASS` |
| `challenges/c816_ntru_ct_poly_mul_guard.py` | `[OK] C816 NTRU Constant-Time Polynomial Multiplication Guard: verified PASS` |
| `challenges/c817_spiffe_spire_svid_domain_guard.py` | `[OK] C817 SPIFFE/SPIRE SVID Trust-Domain Pinning Guard: verified PASS` |
| `challenges/c818_slsa_v1_provenance_builder_guard.py` | `[OK] C818 SLSA v1.0 Provenance Builder & Digest Guard: verified PASS` |
| `challenges/c819_aws_nitro_enclave_pcr_guard.py` | `[OK] C819 AWS Nitro Enclave PCR0/PCR8 Guard: verified PASS` |
| `challenges/c820_fido2_cross_origin_iframe_guard.py` | `[OK] C820 FIDO2 Cross-Origin Iframe & Origin Guard: verified PASS` |
| `challenges/c821_halo2_custom_gate_degree_guard.py` | `[OK] C821 Halo2 Custom-Gate Degree & Selector Guard: verified PASS` |
| `challenges/c822_zkvm_groth16_wrapper_input_guard.py` | `[OK] C822 zkVM Groth16 Wrapper Journal-Hash Guard: verified PASS` |
| `challenges/c823_fri_pcs_merkle_cap_guard.py` | `[OK] C823 FRI-PCS Merkle-Cap Opening Guard: verified PASS` |
| `challenges/c824_mls_external_proposal_auth_guard.py` | `[OK] C824 MLS External-Proposal Sender-Auth Guard: verified PASS` |
| `challenges/c825_megolm_ratchet_forward_secrecy_guard.py` | `[OK] C825 Megolm Ratchet Forward-Secrecy Guard: verified PASS` |
| `challenges/c826_sealed_sender_cert_expiry_guard.py` | `[OK] C826 Signal Sealed-Sender Cert Expiry Guard: verified PASS` |
| `challenges/c827_confidential_space_oidc_hwmodel_guard.py` | `[OK] C827 Confidential Space OIDC hwmodel/swname Guard: verified PASS` |
| `challenges/c828_tpm2_nv_monotonic_counter_guard.py` | `[OK] C828 TPM 2.0 NV Monotonic Counter Guard: verified PASS` |
| `challenges/c829_agentic_mcp_tool_schema_pin_guard.py` | `[OK] C829 Agentic MCP Tool-Schema Pinning Guard: verified PASS` |
| `challenges/c830_pqc_hybrid_tls_keyshare_order_guard.py` | `[OK] C830 TLS 1.3 Hybrid PQ KeyShare HRR Guard: verified PASS` |
| `challenges/c831_mlkem_ek_modulus_check_guard.py` | `[OK] C831 ML-KEM FIPS 203 Sec 7.2 ek Modulus Check Guard: verified PASS` |
| `challenges/c832_mldsa_hedged_randomness_guard.py` | `[OK] C832 ML-DSA Hedged-Randomness Domain Guard: verified PASS` |
| `challenges/c833_slhdsa_ht_root_binding_guard.py` | `[OK] C833 SLH-DSA Hypertree Root-Binding Guard: verified PASS` |
| `challenges/c834_erc4337_valid_until_after_guard.py` | `[OK] C834 ERC-4337 EntryPoint Time-Range Guard: verified PASS` |
| `challenges/c835_bls12381_sync_committee_subgroup_guard.py` | `[OK] C835 BLS12-381 Sync-Committee Subgroup Guard: verified PASS` |
| `challenges/c836_l1_to_l2_message_nonce_guard.py` | `[OK] C836 L1-to-L2 Message-Nonce Monotonicity Guard: verified PASS` |
| `challenges/c837_fulcio_oidc_issuer_subject_guard.py` | `[OK] C837 Fulcio OIDC Issuer & SAN Pinning Guard: verified PASS` |
| `challenges/c838_spiffe_jwt_svid_aud_exp_guard.py` | `[OK] C838 SPIFFE JWT-SVID aud & exp Guard: verified PASS` |
| `challenges/c839_ssh_krl_revoked_serial_guard.py` | `[OK] C839 SSH KRL Revoked Serial & Key-Hash Guard: verified PASS` |
| `challenges/c840_cosign_keyless_rekor_bundle_guard.py` | `[OK] C840 Cosign Keyless Bundle Verification Guard: verified PASS` |
| `challenges/c841_sev_snp_policy_debug_vmpl_guard.py` | `[OK] C841 AMD SEV-SNP POLICY.DEBUG & VMPL Guard: verified PASS` |
| `challenges/c842_sgx_mrsigner_isvsvn_guard.py` | `[OK] C842 Intel SGX MRSIGNER & ISVSVN Guard: verified PASS` |
| `challenges/c843_puf_helper_data_mac_guard.py` | `[OK] C843 Hardware PUF Helper-Data MAC Guard: verified PASS` |
| `challenges/c844_http_msg_sig_rfc9421_guard.py` | `[OK] C844 HTTP Message Signatures RFC 9421 Component Guard: verified PASS` |
| `challenges/c845_oauth21_par_request_uri_guard.py` | `[OK] C845 OAuth 2.1 PAR request_uri Single-Use Guard: verified PASS` |
| `challenges/c846_acme_key_authorization_guard.py` | `[OK] C846 ACME keyAuthorization Binding Guard: verified PASS` |
| `challenges/c847_frodokem_matrix_a_domain_guard.py` | `[OK] C847 FrodoKEM Matrix-A Domain-Separation Guard: verified PASS` |
| `challenges/c848_plonk_public_inputs_order_guard.py` | `[OK] C848 PlonK Public-Inputs Transcript-Order Guard: verified PASS` |
| `challenges/c849_verkle_ipa_update_binding_guard.py` | `[OK] C849 Verkle-Tree IPA Commitment-Update Guard: verified PASS` |
| `challenges/c850_ct_constant_time_memzero_guard.py` | `[OK] C850 Constant-Time Secret-Buffer Zeroization Guard: verified PASS` |
| `challenges/c851_sigstore_sbom_digest_pin_guard.py` | `[OK] C851 Sigstore SBOM Digest-Pinning Guard: verified PASS` |
| `challenges/c852_tuf_delegation_path_glob_guard.py` | `[OK] C852 TUF Delegation Path & Threshold Guard: verified PASS` |
| `challenges/c853_eip712_verifying_contract_guard.py` | `[OK] C853 EIP-712 verifyingContract Binding Guard: verified PASS` |
| `challenges/c854_differential_privacy_clip_norm_guard.py` | `[OK] C854 Differential Privacy Gradient L2-Clipping Guard: verified PASS` |
| `challenges/c855_federated_learning_krum_byzantine_guard.py` | `[OK] C855 Federated Learning Byzantine Median Guard: verified PASS` |
| `challenges/c856_hw_clock_glitch_dual_rail_guard.py` | `[OK] C856 Hardware Clock-Glitch Dual-Rail Counter Guard: verified PASS` |
| `challenges/c857_hw_laser_fi_redundant_verify_guard.py` | `[OK] C857 Hardware Laser FI Redundant-Execution Guard: verified PASS` |
| `challenges/c858_sgx_epid_dcap_tcb_status_guard.py` | `[OK] C858 Intel SGX DCAP TCB_STATUS Guard: verified PASS` |
| `challenges/c859_sev_snp_guest_vmsa_digest_guard.py` | `[OK] C859 AMD SEV-SNP Launch-Digest Guard: verified PASS` |
| `challenges/c860_pkcs11_cka_extractable_policy_guard.py` | `[OK] C860 PKCS#11 HSM CKA_EXTRACTABLE Policy Guard: verified PASS` |
| `challenges/c861_plonk_copy_constraint_wiring_guard.py` | `[OK] C861 PlonK Copy-Constraint Wiring Guard: verified PASS` |
| `challenges/c862_groth16_ic_length_match_guard.py` | `[OK] C862 Groth16 IC-Length Match Guard: verified PASS` |
| `challenges/c863_halo2_lookup_table_range_guard.py` | `[OK] C863 Halo2 Lookup-Table Range Guard: verified PASS` |
| `challenges/c864_nova_ivc_step_counter_guard.py` | `[OK] C864 Nova IVC Step-Counter Guard: verified PASS` |
| `challenges/c865_stark_air_transition_degree_guard.py` | `[OK] C865 STARK AIR Degree & Blowup Guard: verified PASS` |
| `challenges/c866_ethereum_ecrecover_nonzero_guard.py` | `[OK] C866 Ethereum ecrecover Zero-Address Guard: verified PASS` |
| `challenges/c867_erc2612_permit_deadline_nonce_guard.py` | `[OK] C867 ERC-2612 Permit Deadline & Nonce Guard: verified PASS` |
| `challenges/c868_eip712_salt_domain_collision_guard.py` | `[OK] C868 EIP-712 Salt Domain-Collision Guard: verified PASS` |
| `challenges/c869_sigstore_tlog_checkpoint_cosig_guard.py` | `[OK] C869 Sigstore Checkpoint Witness Co-Sig Guard: verified PASS` |
| `challenges/c870_tuf_root_rotation_threshold_guard.py` | `[OK] C870 TUF Root-Key Rotation Threshold Guard: verified PASS` |
| `challenges/c871_oauth_pkce_downgrade_replay_guard.py` | `[OK] C871 OAuth2/OIDC PKCE Downgrade & Auth-Code Replay Guard: verified PASS` |
| `challenges/c872_jwt_kid_traversal_key_confusion_guard.py` | `[OK] C872 JWT kid Path-Traversal & Key-Confusion Chain Guard: verified PASS` |
| `challenges/c873_tls_0rtt_session_ticket_replay_guard.py` | `[OK] C873 TLS 1.3 0-RTT Early-Data Replay & Ticket-Key Guard: verified PASS` |
| `challenges/c874_rowhammer_rsa_crt_fault_guard.py` | `[OK] C874 Rowhammer RSA-CRT Parameter Fault-Check Guard: verified PASS` |
| `challenges/c875_intel_tdx_tdreport_mrtd_rtmr_guard.py` | `[OK] C875 Intel TDX TDREPORT MRTD/RTMR & REPORTDATA Guard: verified PASS` |
| `challenges/c876_riscv_pmp_lock_tor_bypass_guard.py` | `[OK] C876 RISC-V PMP Lock-Bit & TOR-Range Overlap Guard: verified PASS` |
| `challenges/c877_erc4337_paymaster_domain_guard.py` | `[OK] C877 ERC-4337 Paymaster Signature Domain & Time-Window Guard: verified PASS` |
| `challenges/c878_optimistic_bridge_challenge_window_guard.py` | `[OK] C878 Optimistic Bridge Challenge-Window & Finality Guard: verified PASS` |
| `challenges/c879_ai_agent_capability_token_guard.py` | `[OK] C879 AI Agent Tool-Call Capability-Token Scope & Nonce Guard: verified PASS` |
| `challenges/c880_frost_commitment_reuse_binding_guard.py` | `[OK] C880 FROST Threshold Schnorr Commitment-Reuse & Binding Guard: verified PASS` |
| `challenges/c881_threshold_ecdsa_mta_abort_guard.py` | `[OK] C881 Threshold ECDSA MtA Range-Proof & Identifiable-Abort Guard: verified PASS` |
| `challenges/c882_webauthn_backup_signcount_guard.py` | `[OK] C882 WebAuthn/Passkey Backup-State & signCount Rollback Guard: verified PASS` |
| `challenges/c883_kzg_degree_bound_forge_attack.py` | `[OK] C883 KZG Degree-Bound Omission Forgery Attack & Guard: verified PASS` |
| `challenges/c884_hypernova_crossterm_omission_attack.py` | `[OK] C884 HyperNova/ProtoStar Cross-Term Omission Attack & Guard: verified PASS` |
| `challenges/c885_zkvm_memory_timestamp_forge_attack.py` | `[OK] C885 zkVM Memory-Timestamp Stale-Read Forgery Attack & Guard: verified PASS` |
| `challenges/c886_spectre_v1_bounds_bypass_attack.py` | `[OK] C886 Spectre v1 Bounds-Check Bypass Leak Attack & Index-Masking Guard: verified PASS` |
| `challenges/c887_branchy_montgomery_ladder_leak_attack.py` | `[OK] C887 Branchy Montgomery Ladder Key-Bit Leak Attack & Branchless Guard: verified PASS` |
| `challenges/c888_aes_t_table_cache_leak_attack.py` | `[OK] C888 AES T-Table Cache-Line Leak Attack & Constant-Index Guard: verified PASS` |
| `challenges/c889_hybrid_kem_combiner_confusion_attack.py` | `[OK] C889 Hybrid KEM Combiner Transcript-Confusion Attack & Guard: verified PASS` |
| `challenges/c890_falcon_rejection_timing_leak_attack.py` | `[OK] C890 Falcon Gaussian Rejection-Sampling Timing Leak Attack & Guard: verified PASS` |
| `challenges/c891_lms_xmss_state_reuse_attack.py` | `[OK] C891 LMS/XMSS Stateful OTS Index-Reuse Attack & Monotonic Guard: verified PASS` |
| `challenges/c892_ed25519_small_order_malleability_attack.py` | `[OK] C892 Ed25519 Non-Canonical S >= L & Small-Order Malleability Attack & Guard: verified PASS` |
| `challenges/c893_bls12_381_dst_collision_attack.py` | `[OK] C893 BLS12-381 Hash-to-Curve DST-Collision Replay Attack & Guard: verified PASS` |
| `challenges/c894_x25519_all_zero_shared_secret_attack.py` | `[OK] C894 X25519 Small-Order All-Zero Shared-Secret Attack & Guard: verified PASS` |
| `challenges/c895_rsa_oaep_mgf1_truncation_attack.py` | `[OK] C895 RSA-OAEP MGF1 Mask-Length Truncation Attack & Guard: verified PASS` |
| `challenges/c896_rsa_pkcs1_padding_oracle_attack.py` | `[OK] C896 RSA PKCS#1 v1.5 0x00 0x02 Padding-Oracle Leak Attack & Guard: verified PASS` |
| `challenges/c897_aes_gcm_non96_iv_collision_attack.py` | `[OK] C897 AES-GCM Non-96-bit IV GHASH Collision Attack & 96-bit IV Guard: verified PASS` |
| `challenges/c898_hash_domain_suffix_extension_attack.py` | `[OK] C898 BLAKE3/SHA-3 Domain-Separation Suffix-Extension Attack & Guard: verified PASS` |
| `challenges/c899_kdf_memory_cost_downgrade_attack.py` | `[OK] C899 Argon2/scrypt Low-Memory-Cost Parameter Downgrade Attack & Guard: verified PASS` |
| `challenges/c900_csprng_fork_pid_prediction_attack.py` | `[OK] C900 CSPRNG Fork-State PID-Reuse Prediction Attack & Reseed Guard: verified PASS` |
| `challenges/c901_delegatecall_storage_collision_attack.py` | `[OK] C901 Smart-Contract delegatecall Storage-Slot Collision Attack & Guard: verified PASS` |
| `challenges/c902_slsa_materials_substitution_attack.py` | `[OK] C902 SLSA Provenance Materials Digest-Substitution Attack & Guard: verified PASS` |
| `challenges/c903_saml_xsw_wrapping_attack.py` | `[OK] C903 SAML XML-Signature Wrapping (XSW) Attack & Canonical-ID Guard: verified PASS` |
| `challenges/c904_oauth_redirect_open_redirect_attack.py` | `[OK] C904 OAuth2 redirect_uri Open-Redirect Token-Theft Chain Attack & Guard: verified PASS` |
| `challenges/c905_voltage_glitch_gcm_tag_attack.py` | `[OK] C905 Voltage-Glitch AES-GCM Tag-Comparison Loop Bypass Attack & Guard: verified PASS` |
| `challenges/c906_pcie_ide_replay_rollback_attack.py` | `[OK] C906 PCIe IDE/CXL Link-Encryption Replay-Counter Rollback Attack & Guard: verified PASS` |
| `challenges/c907_ml_dsa_context_stripping_attack.py` | `[OK] C907 ML-DSA (Dilithium) Context-String Stripping Attack & Guard: verified PASS` |
| `challenges/c908_mls_treekem_unmerged_leaf_desync_attack.py` | `[OK] C908 MLS TreeKEM Unmerged-Leaf Epoch Desync Attack & Guard: verified PASS` |
| `challenges/c909_noise_prologue_bypass_mitm_attack.py` | `[OK] C909 Noise Protocol Prologue-Bypass MITM Attack & Transcript Guard: verified PASS` |
| `challenges/c910_fiat_shamir_transcript_grinding_attack.py` | `[OK] C910 Fiat-Shamir Weak-Transcript Challenge Grinding Attack & Guard: verified PASS` |
| `challenges/c911_evm_precompile_oog_silent_fail_attack.py` | `[OK] C911 EVM Precompile Gas-Exhaustion Silent-Failure Attack & Guard: verified PASS` |
| `challenges/c912_eip4844_blob_kzg_versioned_hash_attack.py` | `[OK] C912 EIP-4844 Blob-KZG Versioned-Hash Mismatch Attack & Guard: verified PASS` |
| `challenges/c913_sev_tdx_host_rollback_attack.py` | `[OK] C913 SEV-SNP / TDX Host State-Rollback Attack & Monotonic vTPM Counter Guard: verified PASS` |
| `challenges/c914_arm_cca_realm_token_substitution_attack.py` | `[OK] C914 Arm CCA Realm Token-Substitution Attack & Dual-Measurement Guard: verified PASS` |
| `challenges/c915_rsa_sliding_window_flush_reload_attack.py` | `[OK] C915 RSA Sliding-Window Flush+Reload Cache-Timing Attack & Scatter-Gather Guard: verified PASS` |
| `challenges/c916_mcp_tool_poisoning_rug_pull_attack.py` | `[OK] C916 MCP Tool-Poisoning / Rug-Pull Schema Mutation Attack & Digest-Pinning Guard: verified PASS` |
| `challenges/c917_rag_indirect_prompt_injection_attack.py` | `[OK] C917 Indirect Prompt Injection via RAG/Repo Metadata Attack & Taint-Boundary Guard: verified PASS` |
| `challenges/c918_model_weight_pickle_rce_attack.py` | `[OK] C918 Model-Weight Pickle Deserialization RCE Attack & Safetensors Guard: verified PASS` |
| `challenges/c919_compiler_o2_ct_branch_elimination_attack.py` | `[OK] C919 Compiler -O2 Constant-Time Branch Elimination Attack & Barrier Guard: verified PASS` |
| `challenges/c920_spectre_rsb_underflow_attack.py` | `[OK] C920 Spectre-RSB Return-Stack Underflow Attack & Retpoline/RSB-Stuffing Guard: verified PASS` |
| `challenges/c921_oidc_id_token_nonce_omission_attack.py` | `[OK] C921 OIDC id_token Nonce-Omission Replay Attack & Single-Use Nonce Guard: verified PASS` |
| `challenges/c922_webauthn_rpid_hash_subdomain_attack.py` | `[OK] C922 WebAuthn rpIdHash Subdomain-Confusion Attack & Exact-Domain Guard: verified PASS` |
| `challenges/c923_cors_null_origin_credentials_leak_attack.py` | `[OK] C923 CORS Origin: null + Allow-Credentials Leak Attack & Origin-Allowlist Guard: verified PASS` |
| `challenges/c924_gha_pull_request_target_artifact_attack.py` | `[OK] C924 GitHub Actions pull_request_target Artifact-Poisoning Attack & Guard: verified PASS` |
| `challenges/c925_imdsv1_ssrf_token_exfil_attack.py` | `[OK] C925 Cloud IMDSv1 SSRF Credential-Exfiltration Attack & IMDSv2 Token Guard: verified PASS` |
| `challenges/c926_k8s_sa_jwt_audience_confusion_attack.py` | `[OK] C926 Kubernetes ServiceAccount JWT Audience-Confusion Attack & Guard: verified PASS` |
| `challenges/c927_ckks_approx_decryption_key_recovery_attack.py` | `[OK] C927 CKKS Approximate-Decryption Key-Recovery Attack & Noise-Flooding Guard: verified PASS` |
| `challenges/c928_bfv_noise_budget_overflow_attack.py` | `[OK] C928 BFV/BGV Noise-Budget Overflow Plaintext-Wrap Attack & Margin Guard: verified PASS` |
| `challenges/c929_dkg_rogue_key_biasing_attack.py` | `[OK] C929 DKG Last-Mover Rogue-Key Biasing Attack & Commit-Reveal PoP Guard: verified PASS` |
| `challenges/c930_feldman_vss_share_substitution_attack.py` | `[OK] C930 Feldman VSS Share-Substitution Attack & Commitment-Verification Guard: verified PASS` |
| `challenges/c931_x509_name_constraints_sct_bypass_attack.py` | `[OK] C931 X.509 NameConstraints Bypass & CT SCT-Omission Attack & Guard: verified PASS` |
| `challenges/c932_dnssec_ds_chain_stripping_attack.py` | `[OK] C932 DNSSEC DS-Chain Stripping & Expired-RRSIG Fallback Attack & Guard: verified PASS` |
| `challenges/c933_deterministic_db_frequency_leak_attack.py` | `[OK] C933 Deterministic DB Encryption Frequency-Analysis Leak Attack & Guard: verified PASS` |
| `challenges/c934_crime_breach_compression_oracle_attack.py` | `[OK] C934 CRIME/BREACH Compression-Length Oracle Attack & No-Compression Guard: verified PASS` |
| `challenges/c935_pqxdh_opk_exhaustion_downgrade_attack.py` | `[OK] C935 PQXDH/X3DH One-Time Prekey Exhaustion Downgrade Attack & Guard: verified PASS` |
| `challenges/c936_double_ratchet_max_skip_dos_attack.py` | `[OK] C936 Double Ratchet MAX_SKIP Exhaustion DoS Attack & Bounded-Skip Guard: verified PASS` |
| `challenges/c937_ble_knob_entropy_downgrade_attack.py` | `[OK] C937 BLE KNOB Key-Entropy Downgrade Attack & 128-bit Minimum Floor Guard: verified PASS` |
| `challenges/c938_wpa3_dragonblood_timing_leak_attack.py` | `[OK] C938 WPA3 Dragonblood hunt-and-peck Timing Leak Attack & SSWU Guard: verified PASS` |
| `challenges/c939_rpki_roa_maxlength_hijack_attack.py` | `[OK] C939 RPKI ROA maxLength Sub-Prefix Hijack Attack & Valid-Only Filter Guard: verified PASS` |
| `challenges/c940_quic_address_amplification_attack.py` | `[OK] C940 QUIC Unvalidated-Address Amplification Attack & 3x Cap / RETRY Guard: verified PASS` |
| `challenges/c941_dependency_confusion_registry_attack.py` | `[OK] C941 Dependency Confusion Public-vs-Private Registry Attack & Hash-Lock Guard: verified PASS` |
| `challenges/c942_mutable_git_tag_hijack_attack.py` | `[OK] C942 Mutable Git Tag Hijack Attack & Signed-Tag / Commit-SHA Pinning Guard: verified PASS` |
| `challenges/c943_mxss_parser_differential_attack.py` | `[OK] C943 mXSS Parser-Differential Attack & CSP Nonce / Trusted-Types Guard: verified PASS` |
| `challenges/c944_postmessage_origin_wildcard_attack.py` | `[OK] C944 postMessage Wildcard targetOrigin & Missing event.origin Attack & Guard: verified PASS` |
| `challenges/c945_seccomp_toctou_pointer_race_attack.py` | `[OK] C945 TOCTOU seccomp Pointer-Dereference Race Attack & Snapshot Guard: verified PASS` |
| `challenges/c946_container_cgroup_release_agent_escape_attack.py` | `[OK] C946 Container CAP_SYS_ADMIN / cgroup release_agent Escape Attack & Guard: verified PASS` |
| `challenges/c947_5g_suci_null_scheme_downgrade_attack.py` | `[OK] C947 5G SUCI Null-Scheme Downgrade Attack & ECIES Profile A/B Guard: verified PASS` |
| `challenges/c948_emv_unpredictable_number_replay_attack.py` | `[OK] C948 EMV Unpredictable-Number (UN) Replay Attack & Fresh-UN CDOL1 Guard: verified PASS` |
| `challenges/c949_c2pa_hard_binding_hash_mismatch_attack.py` | `[OK] C949 C2PA Content-Credentials Hard-Binding Hash Mismatch Attack & Guard: verified PASS` |
| `challenges/c950_hls_ext_x_key_ssrf_attack.py` | `[OK] C950 HLS #EXT-X-KEY URI SSRF Attack & HTTPS / Private-IP Blocklist Guard: verified PASS` |
| `challenges/c951_polyglot_png_zip_confusion_attack.py` | `[OK] C951 Polyglot PNG/ZIP File-Signature Confusion Attack & Strict-Trailer Guard: verified PASS` |
| `challenges/c952_trojan_source_bidi_override_attack.py` | `[OK] C952 Trojan Source Bidi-Override (U+202E RLO) Spoofing Attack & Guard: verified PASS` |
| `challenges/c953_curve25519_cofactor8_torsion_leak_attack.py` | `[OK] C953 Curve25519 Cofactor-8 Torsion-Component Key-Leak Attack & Clamping Guard: verified PASS` |
| `challenges/c954_ieee754_subnormal_timing_leak_attack.py` | `[OK] C954 IEEE-754 Subnormal / NaN Slow-Path Timing Leak Attack & FTZ/DAZ Guard: verified PASS` |
| `challenges/c955_starttls_buffer_injection_attack.py` | `[OK] C955 STARTTLS Pre-Upgrade Plaintext Buffer Injection Attack & Flush Guard: verified PASS` |
| `challenges/c956_http2_continuation_flood_attack.py` | `[OK] C956 HTTP/2 CONTINUATION Flood / HPACK Bomb Attack & Frame-Cap Guard: verified PASS` |
| `challenges/c957_ntp_clock_stepback_replay_attack.py` | `[OK] C957 NTP / Leap-Second Clock-Stepback Token Replay Attack & Monotonic Guard: verified PASS` |
| `challenges/c958_pte_bitflip_smep_smap_attack.py` | `[OK] C958 Page-Table PTE Single-Bit Flip (U/S or NX) Attack & SMEP/SMAP/ECC Guard: verified PASS` |
| `challenges/c959_utf8_overlong_encoding_traversal_attack.py` | `[OK] C959 UTF-8 Overlong Encoding (%c0%af) Path-Traversal Attack & Guard: verified PASS` |
| `challenges/c960_zip_slip_symlink_escape_attack.py` | `[OK] C960 ZIP Slip / Symlink-Extraction Path-Traversal Attack & Guard: verified PASS` |
| `challenges/c961_roca_weak_prime_fingerprint_attack.py` | `[OK] C961 ROCA (CVE-2017-15361) Weak-Prime Fingerprint Attack & Screening Guard: verified PASS` |
| `challenges/c962_aead_invisible_salamanders_key_commit_attack.py` | `[OK] C962 AEAD Key-Commitment (Invisible Salamanders) Attack & CTX Guard: verified PASS` |
| `challenges/c963_dns_rebinding_ttl0_ssrf_attack.py` | `[OK] C963 DNS Rebinding (TTL=0 Internal-IP Pivot) Attack & Host/IP-Pinning Guard: verified PASS` |
| `challenges/c964_tcp_offpath_blind_rst_injection_attack.py` | `[OK] C964 TCP Off-Path Blind RST Injection Attack & RFC 6528 ISN Guard: verified PASS` |
| `challenges/c965_cold_boot_dram_remanence_attack.py` | `[OK] C965 Cold-Boot DRAM Remanence Key-Recovery Attack & TME/SME Encryption Guard: verified PASS` |
| `challenges/c966_thunderbolt_preboot_dma_evil_maid_attack.py` | `[OK] C966 Thunderbolt/USB4 Pre-Boot DMA Evil-Maid Attack & VT-d/IOMMU Guard: verified PASS` |
| `challenges/c967_rsa_crt_qinv_sign_leak_attack.py` | `[OK] C967 RSA-CRT qinv Sign-Bit / Negative-Remainder Leak Attack & Guard: verified PASS` |
| `challenges/c968_boneh_durfee_lattice_bound_attack.py` | `[OK] C968 Boneh-Durfee Lattice Bound (d < N^0.292) Attack & Minimum-d Guard: verified PASS` |
| `challenges/c969_rsa_partial_key_exposure_attack.py` | `[OK] C969 RSA Partial Key Exposure (LSB/MSB of p) Attack & Zeroization Guard: verified PASS` |
| `challenges/c970_pkcs1_digestinfo_null_injection_attack.py` | `[OK] C970 PKCS#1 v1.5 Bleichenbacher 0x00 Null-Byte Injection in DigestInfo Attack & Guard: verified PASS` |
| `challenges/c971_rsa_multiprime_unbalanced_factor_attack.py` | `[OK] C971 RSA Multi-Prime (p*q*r) Unbalanced Factor-Size Attack & Balanced-Prime Guard: verified PASS` |
| `challenges/c972_ecdsa_minerva_k_bitlength_bias_attack.py` | `[OK] C972 ECDSA k-Bit-Length Bias (Minerva / TPM-Fail) Attack & Constant-Time Scalar Guard: verified PASS` |
| `challenges/c973_sm2_ecdsa_cross_curve_key_reuse_attack.py` | `[OK] C973 SM2 / ECDSA Cross-Curve Key-Reuse Nonce-Recovery Attack & Domain Guard: verified PASS` |
| `challenges/c974_weierstrass_quadratic_twist_dlog_attack.py` | `[OK] C974 Short-Weierstrass Quadratic-Twist DLog Attack & On-Curve Validation Guard: verified PASS` |
| `challenges/c975_bls12_381_naive_rogue_key_attack.py` | `[OK] C975 BLS12-381 Naive Aggregate-Signature Rogue-Key Attack & PoP Guard: verified PASS` |
| `challenges/c976_ed25519ph_pure_domain_confusion_attack.py` | `[OK] C976 Ed25519ph vs PureEd25519 Domain-Confusion Attack & dom2 Guard: verified PASS` |
| `challenges/c977_aes_gcm_siv_nonce_misuse_ghash_attack.py` | `[OK] C977 AES-GCM-SIV Nonce-Misuse GHASH Subkey-Recovery Attack & Unique-Nonce Guard: verified PASS` |
| `challenges/c978_rsa_pss_zero_salt_deterministic_attack.py` | `[OK] C978 RSA-PSS Salt-Length 0 Deterministic-Signing Attack & Minimum-Salt Guard: verified PASS` |
| `challenges/c979_manger_oaep_b_oracle_attack.py` | `[OK] C979 Manger's B-Oracle Attack on RSA-OAEP & Constant-Time Uniform-Error Guard: verified PASS` |
| `challenges/c980_iot_batch_gcd_shared_prime_attack.py` | `[OK] C980 Common-Factor Batch-GCD on IoT/Embedded Routers & CSPRNG-Entropy Guard: verified PASS` |
| `challenges/c981_rsa_small_crt_dp_exponent_attack.py` | `[OK] C981 RSA Small CRT Exponent (dp < N^0.15) Attack & Minimum-dp Guard: verified PASS` |
| `challenges/c982_franklin_reiter_linear_pad_attack.py` | `[OK] C982 Franklin-Reiter Related-Message Linear-Padding Attack & OAEP Guard: verified PASS` |
| `challenges/c983_ecdsa_zero_r_s_check_omission_attack.py` | `[OK] C983 ECDSA r=0 / s=0 Zero-Check Omission Forgery Attack & Range Guard: verified PASS` |
| `challenges/c984_ecdsa_ladderleak_fourier_bias_attack.py` | `[OK] C984 Ladderleak (<1-bit Nonce Side-Channel) Fourier Bias Attack & Constant-Time Guard: verified PASS` |
| `challenges/c985_secp256k1_glv_endomorphism_fault_attack.py` | `[OK] C985 SECP256K1 GLV Endomorphism Scalar-Fault Attack & Dual-Check Guard: verified PASS` |
| `challenges/c986_brainpool_a_minus3_jacobian_mismatch_attack.py` | `[OK] C986 Brainpool / Custom-Curve a=-3 Jacobian Formula Mismatch Attack & Guard: verified PASS` |
| `challenges/c987_ed448_cofactor4_torsion_injection_attack.py` | `[OK] C987 Ed448 / Goldilocks Cofactor-4 Torsion-Point Injection Attack & Guard: verified PASS` |
| `challenges/c988_aes_xts_sector_tweak_reuse_attack.py` | `[OK] C988 AES-XTS Sector-Tweak Reuse & Block-Swap Malleability Attack & Guard: verified PASS` |
| `challenges/c989_rsa_modulus_small_factor_attack.py` | `[OK] C989 RSA Modulus Small Factor (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c990_ecc_ecdsa_nonce_reuse_attack.py` | `[OK] C990 ECC Ecdsa Nonce Reuse (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c991_sym_gcm_nonce_reuse_attack.py` | `[OK] C991 SYM Gcm Nonce Reuse (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c992_pqc_mlkem_fo_reenc_skip_attack.py` | `[OK] C992 PQC Mlkem Fo Reenc Skip (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c993_zk_r1cs_booleanity_omit_attack.py` | `[OK] C993 ZK R1Cs Booleanity Omit (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c994_ct_div_early_exit_time_attack.py` | `[OK] C994 CT Div Early Exit Time (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c995_mpc_spdm_vca_downgrade_attack.py` | `[OK] C995 MPC Spdm Vca Downgrade (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c996_hw_jtag_swd_glitch_attack.py` | `[OK] C996 HW Jtag Swd Glitch (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c997_exp_http_cl_te_smuggle_attack.py` | `[OK] C997 EXP Http Cl Te Smuggle (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c998_web3_evm_create2_meta_attack.py` | `[OK] C998 WEB3 Evm Create2 Meta (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c999_gen_redos_catastrophic_attack.py` | `[OK] C999 GEN Redos Catastrophic (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1000_rsa_crt_fault_leak_attack.py` | `[OK] C1000 RSA Crt Fault Leak (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1001_ecc_invalid_curve_twist_attack.py` | `[OK] C1001 ECC Invalid Curve Twist (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1002_sym_cbc_padding_oracle_attack.py` | `[OK] C1002 SYM Cbc Padding Oracle (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1003_pqc_mldsa_z_norm_omit_attack.py` | `[OK] C1003 PQC Mldsa Z Norm Omit (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1004_zk_plonk_selector_ovlp_attack.py` | `[OK] C1004 ZK Plonk Selector Ovlp (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1005_ct_stlf_4k_alias_stall_attack.py` | `[OK] C1005 CT Stlf 4K Alias Stall (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1006_mpc_ssh_terrapin_trunc_attack.py` | `[OK] C1006 MPC Ssh Terrapin Trunc (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1007_hw_spi_flash_toctou_attack.py` | `[OK] C1007 HW Spi Flash Toctou (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1008_exp_cache_x_fwd_host_attack.py` | `[OK] C1008 EXP Cache X Fwd Host (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1009_web3_npm_postinstall_rce_attack.py` | `[OK] C1009 WEB3 Npm Postinstall Rce (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1010_gen_hashdos_bucket_col_attack.py` | `[OK] C1010 GEN Hashdos Bucket Col (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1011_rsa_oaep_padding_oracle_attack.py` | `[OK] C1011 RSA Oaep Padding Oracle (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1012_ecc_small_subgroup_confine_attack.py` | `[OK] C1012 ECC Small Subgroup Confine (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1013_sym_ctr_nonce_reuse_attack.py` | `[OK] C1013 SYM Ctr Nonce Reuse (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1014_pqc_ntru_dec_fail_oracle_attack.py` | `[OK] C1014 PQC Ntru Dec Fail Oracle (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1015_zk_groth16_malleability_attack.py` | `[OK] C1015 ZK Groth16 Malleability (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1016_ct_avx512_freq_throttle_attack.py` | `[OK] C1016 CT Avx512 Freq Throttle (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1017_mpc_acme_alpn_san_mis_attack.py` | `[OK] C1017 MPC Acme Alpn San Mis (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1018_hw_emfi_aes_rcon_fault_attack.py` | `[OK] C1018 HW Emfi Aes Rcon Fault (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1019_exp_graphql_alias_batch_attack.py` | `[OK] C1019 EXP Graphql Alias Batch (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1020_web3_lora_weight_backdoor_attack.py` | `[OK] C1020 WEB3 Lora Weight Backdoor (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1021_gen_tmp_symlink_race_attack.py` | `[OK] C1021 GEN Tmp Symlink Race (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1022_rsa_pss_salt_collision_attack.py` | `[OK] C1022 RSA Pss Salt Collision (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1023_ecc_malleable_high_s_attack.py` | `[OK] C1023 ECC Malleable High S (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1024_sym_chacha_poly_reuse_attack.py` | `[OK] C1024 SYM Chacha Poly Reuse (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1025_pqc_bike_mdpc_iter_leak_attack.py` | `[OK] C1025 PQC Bike Mdpc Iter Leak (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1026_zk_fri_query_floor_attack.py` | `[OK] C1026 ZK Fri Query Floor (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1027_ct_zero_mul_fastpath_attack.py` | `[OK] C1027 CT Zero Mul Fastpath (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1028_mpc_kerberos_rc4_down_attack.py` | `[OK] C1028 MPC Kerberos Rc4 Down (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1029_hw_efuse_partial_blow_attack.py` | `[OK] C1029 HW Efuse Partial Blow (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1030_exp_jwt_jku_ssrf_jwk_attack.py` | `[OK] C1030 EXP Jwt Jku Ssrf Jwk (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1031_web3_evm_tx_origin_phish_attack.py` | `[OK] C1031 WEB3 Evm Tx Origin Phish (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1032_gen_int_min_abs_ovf_attack.py` | `[OK] C1032 GEN Int Min Abs Ovf (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1033_rsa_wiener_small_d_attack.py` | `[OK] C1033 RSA Wiener Small D (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1034_ecc_minerva_k_bitlen_attack.py` | `[OK] C1034 ECC Minerva K Bitlen (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1035_sym_aes_xts_tweak_reuse_attack.py` | `[OK] C1035 SYM Aes Xts Tweak Reuse (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1036_pqc_slhdsa_wots_checksum_attack.py` | `[OK] C1036 PQC Slhdsa Wots Checksum (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1037_zk_plookup_table_dedup_attack.py` | `[OK] C1037 ZK Plookup Table Dedup (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1038_ct_portsmash_btb_smt_attack.py` | `[OK] C1038 CT Portsmash Btb Smt (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1039_mpc_wireguard_cookie_skip_attack.py` | `[OK] C1039 MPC Wireguard Cookie Skip (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1040_hw_pcie_acs_p2p_dma_attack.py` | `[OK] C1040 HW Pcie Acs P2P Dma (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1041_exp_h2c_upgrade_smuggle_attack.py` | `[OK] C1041 EXP H2C Upgrade Smuggle (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1042_web3_erc4626_first_dep_attack.py` | `[OK] C1042 WEB3 Erc4626 First Dep (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1043_gen_yaml_python_obj_rce_attack.py` | `[OK] C1043 GEN Yaml Python Obj Rce (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1044_rsa_hastad_broadcast_attack.py` | `[OK] C1044 RSA Hastad Broadcast (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1045_ecc_ladderleak_fourier_attack.py` | `[OK] C1045 ECC Ladderleak Fourier (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1046_sym_poly1305_carry_wrap_attack.py` | `[OK] C1046 SYM Poly1305 Carry Wrap (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1047_pqc_kyber_ek_coeff_ovf_attack.py` | `[OK] C1047 PQC Kyber Ek Coeff Ovf (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1048_zk_circom_unassigned_out_attack.py` | `[OK] C1048 ZK Circom Unassigned Out (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1049_ct_spectre_bti_history_attack.py` | `[OK] C1049 CT Spectre Bti History (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1050_mpc_tls13_psk_binder_tr_attack.py` | `[OK] C1050 MPC Tls13 Psk Binder Tr (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1051_hw_rom_memcmp_glitch_attack.py` | `[OK] C1051 HW Rom Memcmp Glitch (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1052_exp_websocket_cswsh_attack.py` | `[OK] C1052 EXP Websocket Cswsh (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1053_web3_mcp_elicitation_inj_attack.py` | `[OK] C1053 WEB3 Mcp Elicitation Inj (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1054_gen_unicode_nfkc_auth_attack.py` | `[OK] C1054 GEN Unicode Nfkc Auth (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1055_rsa_fermat_close_primes_attack.py` | `[OK] C1055 RSA Fermat Close Primes (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1056_ecc_glv_scalar_fault_attack.py` | `[OK] C1056 ECC Glv Scalar Fault (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1057_sym_sha256_len_ext_attack.py` | `[OK] C1057 SYM Sha256 Len Ext (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1058_pqc_dilithium_c_bias_attack.py` | `[OK] C1058 PQC Dilithium C Bias (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1059_zk_halo2_advice_pad_attack.py` | `[OK] C1059 ZK Halo2 Advice Pad (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1060_ct_nan_boxing_type_time_attack.py` | `[OK] C1060 CT Nan Boxing Type Time (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1061_mpc_quic_vn_downgrade_attack.py` | `[OK] C1061 MPC Quic Vn Downgrade (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1062_hw_laser_cswap_fault_attack.py` | `[OK] C1062 HW Laser Cswap Fault (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1063_exp_ssrf_ipv6_mapped_attack.py` | `[OK] C1063 EXP Ssrf Ipv6 Mapped (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1064_web3_delegatecall_slot_attack.py` | `[OK] C1064 WEB3 Delegatecall Slot (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1065_gen_kdf_mem_downgrade_attack.py` | `[OK] C1065 GEN Kdf Mem Downgrade (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1066_rsa_common_modulus_ext_attack.py` | `[OK] C1066 RSA Common Modulus Ext (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1067_ecc_brainpool_a_mismatch_attack.py` | `[OK] C1067 ECC Brainpool A Mismatch (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1068_sym_hmac_long_key_skip_attack.py` | `[OK] C1068 SYM Hmac Long Key Skip (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1069_pqc_falcon_cov_trapdoor_attack.py` | `[OK] C1069 PQC Falcon Cov Trapdoor (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1070_zk_stark_deep_ali_z_attack.py` | `[OK] C1070 ZK Stark Deep Ali Z (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1071_ct_cache_bank_4k_conf_attack.py` | `[OK] C1071 CT Cache Bank 4K Conf (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1072_mpc_noise_ik_kci_leak_attack.py` | `[OK] C1072 MPC Noise Ik Kci Leak (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1073_hw_trustzone_ns_toctou_attack.py` | `[OK] C1073 HW Trustzone Ns Toctou (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1074_exp_tomcat_semicolon_norm_attack.py` | `[OK] C1074 EXP Tomcat Semicolon Norm (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1075_web3_slsa_mat_subst_attack.py` | `[OK] C1075 WEB3 Slsa Mat Subst (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1076_gen_csprng_fork_pid_attack.py` | `[OK] C1076 GEN Csprng Fork Pid (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1077_rsa_roca_subgroup_screen_attack.py` | `[OK] C1077 RSA Roca Subgroup Screen (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1078_ecc_ed448_cofactor4_attack.py` | `[OK] C1078 ECC Ed448 Cofactor4 (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1079_sym_siphash_round_weak_attack.py` | `[OK] C1079 SYM Siphash Round Weak (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1080_pqc_frodokem_seeda_reuse_attack.py` | `[OK] C1080 PQC Frodokem Seeda Reuse (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1081_zk_groth16_tau_leak_attack.py` | `[OK] C1081 ZK Groth16 Tau Leak (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1082_ct_stride_prefetch_leak_attack.py` | `[OK] C1082 CT Stride Prefetch Leak (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1083_mpc_oauth_dpop_ath_omit_attack.py` | `[OK] C1083 MPC Oauth Dpop Ath Omit (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1084_hw_riscv_mprv_escalate_attack.py` | `[OK] C1084 HW Riscv Mprv Escalate (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1085_exp_oauth_redirect_open_attack.py` | `[OK] C1085 EXP Oauth Redirect Open (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1086_web3_mcp_tool_rug_pull_attack.py` | `[OK] C1086 WEB3 Mcp Tool Rug Pull (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1087_gen_crime_breach_comp_attack.py` | `[OK] C1087 GEN Crime Breach Comp (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1088_rsa_multiprime_unbalanced_attack.py` | `[OK] C1088 RSA Multiprime Unbalanced (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1089_ecc_ed25519_small_order_attack.py` | `[OK] C1089 ECC Ed25519 Small Order (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1090_sym_cbc_mac_var_len_attack.py` | `[OK] C1090 SYM Cbc Mac Var Len (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1091_pqc_mceliece_bm_timing_attack.py` | `[OK] C1091 PQC Mceliece Bm Timing (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1092_zk_pasta_field_wrap_attack.py` | `[OK] C1092 ZK Pasta Field Wrap (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1093_ct_hamming_dist_reg_attack.py` | `[OK] C1093 CT Hamming Dist Reg (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1094_mpc_saml_slo_unauth_attack.py` | `[OK] C1094 MPC Saml Slo Unauth (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1095_hw_tpm_s3_pcr_reset_attack.py` | `[OK] C1095 HW Tpm S3 Pcr Reset (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1096_exp_saml_xsw_wrapping_attack.py` | `[OK] C1096 EXP Saml Xsw Wrapping (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1097_web3_rag_indirect_inj_attack.py` | `[OK] C1097 WEB3 Rag Indirect Inj (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1098_gen_ntp_stepback_ttl_attack.py` | `[OK] C1098 GEN Ntp Stepback Ttl (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1099_rsa_blinding_omission_attack.py` | `[OK] C1099 RSA Blinding Omission (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1100_ecc_bls_rogue_key_pop_attack.py` | `[OK] C1100 ECC Bls Rogue Key Pop (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1101_sym_hkdf_salt_omission_attack.py` | `[OK] C1101 SYM Hkdf Salt Omission (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1102_pqc_hybrid_kem_combiner_attack.py` | `[OK] C1102 PQC Hybrid Kem Combiner (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1103_zk_kzg_degree_bound_attack.py` | `[OK] C1103 ZK Kzg Degree Bound (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1104_ct_spectre_v1_nospec_attack.py` | `[OK] C1104 CT Spectre V1 Nospec (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1105_mpc_dkg_rogue_key_bias_attack.py` | `[OK] C1105 MPC Dkg Rogue Key Bias (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1106_hw_sev_tdx_rollback_attack.py` | `[OK] C1106 HW Sev Tdx Rollback (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1107_exp_cors_null_acac_attack.py` | `[OK] C1107 EXP Cors Null Acac (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1108_web3_pickle_weight_rce_attack.py` | `[OK] C1108 WEB3 Pickle Weight Rce (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1109_gen_weak_prng_seed_attack.py` | `[OK] C1109 GEN Weak Prng Seed (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1110_rsa_pkcs1_bleichenbacher_attack.py` | `[OK] C1110 RSA Pkcs1 Bleichenbacher (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1111_ecc_x25519_all_zero_attack.py` | `[OK] C1111 ECC X25519 All Zero (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1112_sym_aead_key_commit_attack.py` | `[OK] C1112 SYM Aead Key Commit (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1113_pqc_lms_ots_state_reuse_attack.py` | `[OK] C1113 PQC Lms Ots State Reuse (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1114_zk_hypernova_crossterm_attack.py` | `[OK] C1114 ZK Hypernova Crossterm (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1115_ct_branchy_mont_ladder_attack.py` | `[OK] C1115 CT Branchy Mont Ladder (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1116_mpc_feldman_vss_subst_attack.py` | `[OK] C1116 MPC Feldman Vss Subst (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1117_hw_arm_cca_token_sub_attack.py` | `[OK] C1117 HW Arm Cca Token Sub (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1118_exp_imdsv1_ssrf_exfil_attack.py` | `[OK] C1118 EXP Imdsv1 Ssrf Exfil (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1119_web3_gha_prt_artifact_attack.py` | `[OK] C1119 WEB3 Gha Prt Artifact (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1120_gen_path_canon_bypass_attack.py` | `[OK] C1120 GEN Path Canon Bypass (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1121_rsa_mgf1_truncation_attack.py` | `[OK] C1121 RSA Mgf1 Truncation (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1122_ecc_sm2_cross_curve_attack.py` | `[OK] C1122 ECC Sm2 Cross Curve (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1123_sym_gcm_non96_iv_attack.py` | `[OK] C1123 SYM Gcm Non96 Iv (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1124_pqc_ckks_approx_key_rec_attack.py` | `[OK] C1124 PQC Ckks Approx Key Rec (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1125_zk_zkvm_mem_timestamp_attack.py` | `[OK] C1125 ZK Zkvm Mem Timestamp (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1126_ct_aes_ttable_cache_attack.py` | `[OK] C1126 CT Aes Ttable Cache (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1127_mpc_dnssec_ds_strip_attack.py` | `[OK] C1127 MPC Dnssec Ds Strip (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1128_hw_rsa_window_flush_rel_attack.py` | `[OK] C1128 HW Rsa Window Flush Rel (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1129_exp_k8s_sa_jwt_aud_attack.py` | `[OK] C1129 EXP K8S Sa Jwt Aud (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1130_web3_x509_name_constr_attack.py` | `[OK] C1130 WEB3 X509 Name Constr (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1131_gen_zip_bomb_ratio_attack.py` | `[OK] C1131 GEN Zip Bomb Ratio (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1132_rsa_manger_b_oracle_attack.py` | `[OK] C1132 RSA Manger B Oracle (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1133_ecc_rfc9380_dst_collision_attack.py` | `[OK] C1133 ECC Rfc9380 Dst Collision (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1134_sym_domain_suffix_ext_attack.py` | `[OK] C1134 SYM Domain Suffix Ext (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1135_pqc_bfv_noise_overflow_attack.py` | `[OK] C1135 PQC Bfv Noise Overflow (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1136_zk_fiat_shamir_grind_attack.py` | `[OK] C1136 ZK Fiat Shamir Grind (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1137_ct_compiler_o2_branch_attack.py` | `[OK] C1137 CT Compiler O2 Branch (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1138_mpc_pqxdh_opk_exhaust_attack.py` | `[OK] C1138 MPC Pqxdh Opk Exhaust (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1139_hw_spectre_rsb_under_attack.py` | `[OK] C1139 HW Spectre Rsb Under (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1140_exp_rpki_roa_maxlen_attack.py` | `[OK] C1140 EXP Rpki Roa Maxlen (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1141_web3_dep_confusion_reg_attack.py` | `[OK] C1141 WEB3 Dep Confusion Reg (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1142_gen_xml_xxe_entity_attack.py` | `[OK] C1142 GEN Xml Xxe Entity (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1143_rsa_dp_small_crt_attack.py` | `[OK] C1143 RSA Dp Small Crt (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1144_ecc_ed25519ph_dom2_split_attack.py` | `[OK] C1144 ECC Ed25519Ph Dom2 Split (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1145_sym_dte_db_frequency_attack.py` | `[OK] C1145 SYM Dte Db Frequency (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1146_pqc_mldsa_ctx_stripping_attack.py` | `[OK] C1146 PQC Mldsa Ctx Stripping (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1147_zk_evm_precompile_oog_attack.py` | `[OK] C1147 ZK Evm Precompile Oog (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1148_ct_ieee754_subnormal_attack.py` | `[OK] C1148 CT Ieee754 Subnormal (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1149_mpc_ratchet_max_skip_attack.py` | `[OK] C1149 MPC Ratchet Max Skip (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1150_hw_ble_knob_entropy_attack.py` | `[OK] C1150 HW Ble Knob Entropy (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1151_exp_quic_amp_unval_attack.py` | `[OK] C1151 EXP Quic Amp Unval (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1152_web3_mutable_git_tag_attack.py` | `[OK] C1152 WEB3 Mutable Git Tag (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1153_gen_ssti_jinja_sandbox_attack.py` | `[OK] C1153 GEN Ssti Jinja Sandbox (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1154_rsa_franklin_reiter_lin_attack.py` | `[OK] C1154 RSA Franklin Reiter Lin (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1155_ecc_zero_r_s_omission_attack.py` | `[OK] C1155 ECC Zero R S Omission (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1156_sym_ecb_ind_cpa_leak_attack.py` | `[OK] C1156 SYM Ecb Ind Cpa Leak (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1157_pqc_lwe_babai_cvp_leak_attack.py` | `[OK] C1157 PQC Lwe Babai Cvp Leak (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1158_zk_eip4844_kzg_hash_attack.py` | `[OK] C1158 ZK Eip4844 Kzg Hash (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1159_ct_kocher_modexp_time_attack.py` | `[OK] C1159 CT Kocher Modexp Time (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1160_mpc_starttls_buf_inject_attack.py` | `[OK] C1160 MPC Starttls Buf Inject (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1161_hw_wpa3_dragonblood_attack.py` | `[OK] C1161 HW Wpa3 Dragonblood (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1162_exp_mxss_parser_diff_attack.py` | `[OK] C1162 EXP Mxss Parser Diff (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1163_web3_c2pa_hard_binding_attack.py` | `[OK] C1163 WEB3 C2Pa Hard Binding (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1164_gen_deser_gadget_chain_attack.py` | `[OK] C1164 GEN Deser Gadget Chain (v1) Attack & Hardened Guard: verified PASS` |
| `challenges/c1165_rsa_modulus_small_factor_v2_attack.py` | `[OK] C1165 RSA Modulus Small Factor (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1166_ecc_ecdsa_nonce_reuse_v2_attack.py` | `[OK] C1166 ECC Ecdsa Nonce Reuse (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1167_sym_gcm_nonce_reuse_v2_attack.py` | `[OK] C1167 SYM Gcm Nonce Reuse (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1168_pqc_mlkem_fo_reenc_skip_v2_attack.py` | `[OK] C1168 PQC Mlkem Fo Reenc Skip (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1169_zk_r1cs_booleanity_omit_v2_attack.py` | `[OK] C1169 ZK R1Cs Booleanity Omit (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1170_ct_div_early_exit_time_v2_attack.py` | `[OK] C1170 CT Div Early Exit Time (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1171_mpc_spdm_vca_downgrade_v2_attack.py` | `[OK] C1171 MPC Spdm Vca Downgrade (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1172_hw_jtag_swd_glitch_v2_attack.py` | `[OK] C1172 HW Jtag Swd Glitch (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1173_exp_http_cl_te_smuggle_v2_attack.py` | `[OK] C1173 EXP Http Cl Te Smuggle (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1174_web3_evm_create2_meta_v2_attack.py` | `[OK] C1174 WEB3 Evm Create2 Meta (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1175_gen_redos_catastrophic_v2_attack.py` | `[OK] C1175 GEN Redos Catastrophic (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1176_rsa_crt_fault_leak_v2_attack.py` | `[OK] C1176 RSA Crt Fault Leak (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1177_ecc_invalid_curve_twist_v2_attack.py` | `[OK] C1177 ECC Invalid Curve Twist (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1178_sym_cbc_padding_oracle_v2_attack.py` | `[OK] C1178 SYM Cbc Padding Oracle (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1179_pqc_mldsa_z_norm_omit_v2_attack.py` | `[OK] C1179 PQC Mldsa Z Norm Omit (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1180_zk_plonk_selector_ovlp_v2_attack.py` | `[OK] C1180 ZK Plonk Selector Ovlp (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1181_ct_stlf_4k_alias_stall_v2_attack.py` | `[OK] C1181 CT Stlf 4K Alias Stall (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1182_mpc_ssh_terrapin_trunc_v2_attack.py` | `[OK] C1182 MPC Ssh Terrapin Trunc (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1183_hw_spi_flash_toctou_v2_attack.py` | `[OK] C1183 HW Spi Flash Toctou (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1184_exp_cache_x_fwd_host_v2_attack.py` | `[OK] C1184 EXP Cache X Fwd Host (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1185_web3_npm_postinstall_rce_v2_attack.py` | `[OK] C1185 WEB3 Npm Postinstall Rce (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1186_gen_hashdos_bucket_col_v2_attack.py` | `[OK] C1186 GEN Hashdos Bucket Col (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1187_rsa_oaep_padding_oracle_v2_attack.py` | `[OK] C1187 RSA Oaep Padding Oracle (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1188_ecc_small_subgroup_confine_v2_attack.py` | `[OK] C1188 ECC Small Subgroup Confine (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1189_sym_ctr_nonce_reuse_v2_attack.py` | `[OK] C1189 SYM Ctr Nonce Reuse (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1190_pqc_ntru_dec_fail_oracle_v2_attack.py` | `[OK] C1190 PQC Ntru Dec Fail Oracle (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1191_zk_groth16_malleability_v2_attack.py` | `[OK] C1191 ZK Groth16 Malleability (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1192_ct_avx512_freq_throttle_v2_attack.py` | `[OK] C1192 CT Avx512 Freq Throttle (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1193_mpc_acme_alpn_san_mis_v2_attack.py` | `[OK] C1193 MPC Acme Alpn San Mis (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1194_hw_emfi_aes_rcon_fault_v2_attack.py` | `[OK] C1194 HW Emfi Aes Rcon Fault (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1195_exp_graphql_alias_batch_v2_attack.py` | `[OK] C1195 EXP Graphql Alias Batch (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1196_web3_lora_weight_backdoor_v2_attack.py` | `[OK] C1196 WEB3 Lora Weight Backdoor (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1197_gen_tmp_symlink_race_v2_attack.py` | `[OK] C1197 GEN Tmp Symlink Race (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1198_rsa_pss_salt_collision_v2_attack.py` | `[OK] C1198 RSA Pss Salt Collision (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1199_ecc_malleable_high_s_v2_attack.py` | `[OK] C1199 ECC Malleable High S (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1200_sym_chacha_poly_reuse_v2_attack.py` | `[OK] C1200 SYM Chacha Poly Reuse (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1201_pqc_bike_mdpc_iter_leak_v2_attack.py` | `[OK] C1201 PQC Bike Mdpc Iter Leak (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1202_zk_fri_query_floor_v2_attack.py` | `[OK] C1202 ZK Fri Query Floor (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1203_ct_zero_mul_fastpath_v2_attack.py` | `[OK] C1203 CT Zero Mul Fastpath (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1204_mpc_kerberos_rc4_down_v2_attack.py` | `[OK] C1204 MPC Kerberos Rc4 Down (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1205_hw_efuse_partial_blow_v2_attack.py` | `[OK] C1205 HW Efuse Partial Blow (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1206_exp_jwt_jku_ssrf_jwk_v2_attack.py` | `[OK] C1206 EXP Jwt Jku Ssrf Jwk (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1207_web3_evm_tx_origin_phish_v2_attack.py` | `[OK] C1207 WEB3 Evm Tx Origin Phish (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1208_gen_int_min_abs_ovf_v2_attack.py` | `[OK] C1208 GEN Int Min Abs Ovf (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1209_rsa_wiener_small_d_v2_attack.py` | `[OK] C1209 RSA Wiener Small D (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1210_ecc_minerva_k_bitlen_v2_attack.py` | `[OK] C1210 ECC Minerva K Bitlen (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1211_sym_aes_xts_tweak_reuse_v2_attack.py` | `[OK] C1211 SYM Aes Xts Tweak Reuse (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1212_pqc_slhdsa_wots_checksum_v2_attack.py` | `[OK] C1212 PQC Slhdsa Wots Checksum (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1213_zk_plookup_table_dedup_v2_attack.py` | `[OK] C1213 ZK Plookup Table Dedup (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1214_ct_portsmash_btb_smt_v2_attack.py` | `[OK] C1214 CT Portsmash Btb Smt (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1215_mpc_wireguard_cookie_skip_v2_attack.py` | `[OK] C1215 MPC Wireguard Cookie Skip (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1216_hw_pcie_acs_p2p_dma_v2_attack.py` | `[OK] C1216 HW Pcie Acs P2P Dma (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1217_exp_h2c_upgrade_smuggle_v2_attack.py` | `[OK] C1217 EXP H2C Upgrade Smuggle (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1218_web3_erc4626_first_dep_v2_attack.py` | `[OK] C1218 WEB3 Erc4626 First Dep (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1219_gen_yaml_python_obj_rce_v2_attack.py` | `[OK] C1219 GEN Yaml Python Obj Rce (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1220_rsa_hastad_broadcast_v2_attack.py` | `[OK] C1220 RSA Hastad Broadcast (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1221_ecc_ladderleak_fourier_v2_attack.py` | `[OK] C1221 ECC Ladderleak Fourier (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1222_sym_poly1305_carry_wrap_v2_attack.py` | `[OK] C1222 SYM Poly1305 Carry Wrap (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1223_pqc_kyber_ek_coeff_ovf_v2_attack.py` | `[OK] C1223 PQC Kyber Ek Coeff Ovf (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1224_zk_circom_unassigned_out_v2_attack.py` | `[OK] C1224 ZK Circom Unassigned Out (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1225_ct_spectre_bti_history_v2_attack.py` | `[OK] C1225 CT Spectre Bti History (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1226_mpc_tls13_psk_binder_tr_v2_attack.py` | `[OK] C1226 MPC Tls13 Psk Binder Tr (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1227_hw_rom_memcmp_glitch_v2_attack.py` | `[OK] C1227 HW Rom Memcmp Glitch (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1228_exp_websocket_cswsh_v2_attack.py` | `[OK] C1228 EXP Websocket Cswsh (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1229_web3_mcp_elicitation_inj_v2_attack.py` | `[OK] C1229 WEB3 Mcp Elicitation Inj (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1230_gen_unicode_nfkc_auth_v2_attack.py` | `[OK] C1230 GEN Unicode Nfkc Auth (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1231_rsa_fermat_close_primes_v2_attack.py` | `[OK] C1231 RSA Fermat Close Primes (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1232_ecc_glv_scalar_fault_v2_attack.py` | `[OK] C1232 ECC Glv Scalar Fault (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1233_sym_sha256_len_ext_v2_attack.py` | `[OK] C1233 SYM Sha256 Len Ext (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1234_pqc_dilithium_c_bias_v2_attack.py` | `[OK] C1234 PQC Dilithium C Bias (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1235_zk_halo2_advice_pad_v2_attack.py` | `[OK] C1235 ZK Halo2 Advice Pad (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1236_ct_nan_boxing_type_time_v2_attack.py` | `[OK] C1236 CT Nan Boxing Type Time (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1237_mpc_quic_vn_downgrade_v2_attack.py` | `[OK] C1237 MPC Quic Vn Downgrade (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1238_hw_laser_cswap_fault_v2_attack.py` | `[OK] C1238 HW Laser Cswap Fault (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1239_exp_ssrf_ipv6_mapped_v2_attack.py` | `[OK] C1239 EXP Ssrf Ipv6 Mapped (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1240_web3_delegatecall_slot_v2_attack.py` | `[OK] C1240 WEB3 Delegatecall Slot (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1241_gen_kdf_mem_downgrade_v2_attack.py` | `[OK] C1241 GEN Kdf Mem Downgrade (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1242_rsa_common_modulus_ext_v2_attack.py` | `[OK] C1242 RSA Common Modulus Ext (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1243_ecc_brainpool_a_mismatch_v2_attack.py` | `[OK] C1243 ECC Brainpool A Mismatch (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1244_sym_hmac_long_key_skip_v2_attack.py` | `[OK] C1244 SYM Hmac Long Key Skip (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1245_pqc_falcon_cov_trapdoor_v2_attack.py` | `[OK] C1245 PQC Falcon Cov Trapdoor (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1246_zk_stark_deep_ali_z_v2_attack.py` | `[OK] C1246 ZK Stark Deep Ali Z (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1247_ct_cache_bank_4k_conf_v2_attack.py` | `[OK] C1247 CT Cache Bank 4K Conf (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1248_mpc_noise_ik_kci_leak_v2_attack.py` | `[OK] C1248 MPC Noise Ik Kci Leak (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1249_hw_trustzone_ns_toctou_v2_attack.py` | `[OK] C1249 HW Trustzone Ns Toctou (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1250_exp_tomcat_semicolon_norm_v2_attack.py` | `[OK] C1250 EXP Tomcat Semicolon Norm (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1251_web3_slsa_mat_subst_v2_attack.py` | `[OK] C1251 WEB3 Slsa Mat Subst (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1252_gen_csprng_fork_pid_v2_attack.py` | `[OK] C1252 GEN Csprng Fork Pid (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1253_rsa_roca_subgroup_screen_v2_attack.py` | `[OK] C1253 RSA Roca Subgroup Screen (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1254_ecc_ed448_cofactor4_v2_attack.py` | `[OK] C1254 ECC Ed448 Cofactor4 (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1255_sym_siphash_round_weak_v2_attack.py` | `[OK] C1255 SYM Siphash Round Weak (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1256_pqc_frodokem_seeda_reuse_v2_attack.py` | `[OK] C1256 PQC Frodokem Seeda Reuse (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1257_zk_groth16_tau_leak_v2_attack.py` | `[OK] C1257 ZK Groth16 Tau Leak (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1258_ct_stride_prefetch_leak_v2_attack.py` | `[OK] C1258 CT Stride Prefetch Leak (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1259_mpc_oauth_dpop_ath_omit_v2_attack.py` | `[OK] C1259 MPC Oauth Dpop Ath Omit (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1260_hw_riscv_mprv_escalate_v2_attack.py` | `[OK] C1260 HW Riscv Mprv Escalate (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1261_exp_oauth_redirect_open_v2_attack.py` | `[OK] C1261 EXP Oauth Redirect Open (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1262_web3_mcp_tool_rug_pull_v2_attack.py` | `[OK] C1262 WEB3 Mcp Tool Rug Pull (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1263_gen_crime_breach_comp_v2_attack.py` | `[OK] C1263 GEN Crime Breach Comp (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1264_rsa_multiprime_unbalanced_v2_attack.py` | `[OK] C1264 RSA Multiprime Unbalanced (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1265_ecc_ed25519_small_order_v2_attack.py` | `[OK] C1265 ECC Ed25519 Small Order (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1266_sym_cbc_mac_var_len_v2_attack.py` | `[OK] C1266 SYM Cbc Mac Var Len (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1267_pqc_mceliece_bm_timing_v2_attack.py` | `[OK] C1267 PQC Mceliece Bm Timing (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1268_zk_pasta_field_wrap_v2_attack.py` | `[OK] C1268 ZK Pasta Field Wrap (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1269_ct_hamming_dist_reg_v2_attack.py` | `[OK] C1269 CT Hamming Dist Reg (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1270_mpc_saml_slo_unauth_v2_attack.py` | `[OK] C1270 MPC Saml Slo Unauth (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1271_hw_tpm_s3_pcr_reset_v2_attack.py` | `[OK] C1271 HW Tpm S3 Pcr Reset (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1272_exp_saml_xsw_wrapping_v2_attack.py` | `[OK] C1272 EXP Saml Xsw Wrapping (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1273_web3_rag_indirect_inj_v2_attack.py` | `[OK] C1273 WEB3 Rag Indirect Inj (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1274_gen_ntp_stepback_ttl_v2_attack.py` | `[OK] C1274 GEN Ntp Stepback Ttl (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1275_rsa_blinding_omission_v2_attack.py` | `[OK] C1275 RSA Blinding Omission (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1276_ecc_bls_rogue_key_pop_v2_attack.py` | `[OK] C1276 ECC Bls Rogue Key Pop (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1277_sym_hkdf_salt_omission_v2_attack.py` | `[OK] C1277 SYM Hkdf Salt Omission (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1278_pqc_hybrid_kem_combiner_v2_attack.py` | `[OK] C1278 PQC Hybrid Kem Combiner (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1279_zk_kzg_degree_bound_v2_attack.py` | `[OK] C1279 ZK Kzg Degree Bound (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1280_ct_spectre_v1_nospec_v2_attack.py` | `[OK] C1280 CT Spectre V1 Nospec (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1281_mpc_dkg_rogue_key_bias_v2_attack.py` | `[OK] C1281 MPC Dkg Rogue Key Bias (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1282_hw_sev_tdx_rollback_v2_attack.py` | `[OK] C1282 HW Sev Tdx Rollback (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1283_exp_cors_null_acac_v2_attack.py` | `[OK] C1283 EXP Cors Null Acac (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1284_web3_pickle_weight_rce_v2_attack.py` | `[OK] C1284 WEB3 Pickle Weight Rce (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1285_gen_weak_prng_seed_v2_attack.py` | `[OK] C1285 GEN Weak Prng Seed (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1286_rsa_pkcs1_bleichenbacher_v2_attack.py` | `[OK] C1286 RSA Pkcs1 Bleichenbacher (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1287_ecc_x25519_all_zero_v2_attack.py` | `[OK] C1287 ECC X25519 All Zero (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1288_sym_aead_key_commit_v2_attack.py` | `[OK] C1288 SYM Aead Key Commit (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1289_pqc_lms_ots_state_reuse_v2_attack.py` | `[OK] C1289 PQC Lms Ots State Reuse (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1290_zk_hypernova_crossterm_v2_attack.py` | `[OK] C1290 ZK Hypernova Crossterm (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1291_ct_branchy_mont_ladder_v2_attack.py` | `[OK] C1291 CT Branchy Mont Ladder (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1292_mpc_feldman_vss_subst_v2_attack.py` | `[OK] C1292 MPC Feldman Vss Subst (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1293_hw_arm_cca_token_sub_v2_attack.py` | `[OK] C1293 HW Arm Cca Token Sub (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1294_exp_imdsv1_ssrf_exfil_v2_attack.py` | `[OK] C1294 EXP Imdsv1 Ssrf Exfil (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1295_web3_gha_prt_artifact_v2_attack.py` | `[OK] C1295 WEB3 Gha Prt Artifact (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1296_gen_path_canon_bypass_v2_attack.py` | `[OK] C1296 GEN Path Canon Bypass (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1297_rsa_mgf1_truncation_v2_attack.py` | `[OK] C1297 RSA Mgf1 Truncation (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1298_ecc_sm2_cross_curve_v2_attack.py` | `[OK] C1298 ECC Sm2 Cross Curve (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1299_sym_gcm_non96_iv_v2_attack.py` | `[OK] C1299 SYM Gcm Non96 Iv (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1300_pqc_ckks_approx_key_rec_v2_attack.py` | `[OK] C1300 PQC Ckks Approx Key Rec (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1301_zk_zkvm_mem_timestamp_v2_attack.py` | `[OK] C1301 ZK Zkvm Mem Timestamp (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1302_ct_aes_ttable_cache_v2_attack.py` | `[OK] C1302 CT Aes Ttable Cache (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1303_mpc_dnssec_ds_strip_v2_attack.py` | `[OK] C1303 MPC Dnssec Ds Strip (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1304_hw_rsa_window_flush_rel_v2_attack.py` | `[OK] C1304 HW Rsa Window Flush Rel (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1305_exp_k8s_sa_jwt_aud_v2_attack.py` | `[OK] C1305 EXP K8S Sa Jwt Aud (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1306_web3_x509_name_constr_v2_attack.py` | `[OK] C1306 WEB3 X509 Name Constr (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1307_gen_zip_bomb_ratio_v2_attack.py` | `[OK] C1307 GEN Zip Bomb Ratio (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1308_rsa_manger_b_oracle_v2_attack.py` | `[OK] C1308 RSA Manger B Oracle (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1309_ecc_rfc9380_dst_collision_v2_attack.py` | `[OK] C1309 ECC Rfc9380 Dst Collision (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1310_sym_domain_suffix_ext_v2_attack.py` | `[OK] C1310 SYM Domain Suffix Ext (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1311_pqc_bfv_noise_overflow_v2_attack.py` | `[OK] C1311 PQC Bfv Noise Overflow (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1312_zk_fiat_shamir_grind_v2_attack.py` | `[OK] C1312 ZK Fiat Shamir Grind (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1313_ct_compiler_o2_branch_v2_attack.py` | `[OK] C1313 CT Compiler O2 Branch (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1314_mpc_pqxdh_opk_exhaust_v2_attack.py` | `[OK] C1314 MPC Pqxdh Opk Exhaust (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1315_hw_spectre_rsb_under_v2_attack.py` | `[OK] C1315 HW Spectre Rsb Under (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1316_exp_rpki_roa_maxlen_v2_attack.py` | `[OK] C1316 EXP Rpki Roa Maxlen (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1317_web3_dep_confusion_reg_v2_attack.py` | `[OK] C1317 WEB3 Dep Confusion Reg (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1318_gen_xml_xxe_entity_v2_attack.py` | `[OK] C1318 GEN Xml Xxe Entity (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1319_rsa_dp_small_crt_v2_attack.py` | `[OK] C1319 RSA Dp Small Crt (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1320_ecc_ed25519ph_dom2_split_v2_attack.py` | `[OK] C1320 ECC Ed25519Ph Dom2 Split (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1321_sym_dte_db_frequency_v2_attack.py` | `[OK] C1321 SYM Dte Db Frequency (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1322_pqc_mldsa_ctx_stripping_v2_attack.py` | `[OK] C1322 PQC Mldsa Ctx Stripping (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1323_zk_evm_precompile_oog_v2_attack.py` | `[OK] C1323 ZK Evm Precompile Oog (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1324_ct_ieee754_subnormal_v2_attack.py` | `[OK] C1324 CT Ieee754 Subnormal (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1325_mpc_ratchet_max_skip_v2_attack.py` | `[OK] C1325 MPC Ratchet Max Skip (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1326_hw_ble_knob_entropy_v2_attack.py` | `[OK] C1326 HW Ble Knob Entropy (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1327_exp_quic_amp_unval_v2_attack.py` | `[OK] C1327 EXP Quic Amp Unval (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1328_web3_mutable_git_tag_v2_attack.py` | `[OK] C1328 WEB3 Mutable Git Tag (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1329_gen_ssti_jinja_sandbox_v2_attack.py` | `[OK] C1329 GEN Ssti Jinja Sandbox (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1330_rsa_franklin_reiter_lin_v2_attack.py` | `[OK] C1330 RSA Franklin Reiter Lin (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1331_ecc_zero_r_s_omission_v2_attack.py` | `[OK] C1331 ECC Zero R S Omission (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1332_sym_ecb_ind_cpa_leak_v2_attack.py` | `[OK] C1332 SYM Ecb Ind Cpa Leak (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1333_pqc_lwe_babai_cvp_leak_v2_attack.py` | `[OK] C1333 PQC Lwe Babai Cvp Leak (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1334_zk_eip4844_kzg_hash_v2_attack.py` | `[OK] C1334 ZK Eip4844 Kzg Hash (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1335_ct_kocher_modexp_time_v2_attack.py` | `[OK] C1335 CT Kocher Modexp Time (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1336_mpc_starttls_buf_inject_v2_attack.py` | `[OK] C1336 MPC Starttls Buf Inject (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1337_hw_wpa3_dragonblood_v2_attack.py` | `[OK] C1337 HW Wpa3 Dragonblood (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1338_exp_mxss_parser_diff_v2_attack.py` | `[OK] C1338 EXP Mxss Parser Diff (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1339_web3_c2pa_hard_binding_v2_attack.py` | `[OK] C1339 WEB3 C2Pa Hard Binding (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1340_gen_deser_gadget_chain_v2_attack.py` | `[OK] C1340 GEN Deser Gadget Chain (v2) Attack & Hardened Guard: verified PASS` |
| `challenges/c1341_rsa_modulus_small_factor_v3_attack.py` | `[OK] C1341 RSA Modulus Small Factor (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1342_ecc_ecdsa_nonce_reuse_v3_attack.py` | `[OK] C1342 ECC Ecdsa Nonce Reuse (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1343_sym_gcm_nonce_reuse_v3_attack.py` | `[OK] C1343 SYM Gcm Nonce Reuse (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1344_pqc_mlkem_fo_reenc_skip_v3_attack.py` | `[OK] C1344 PQC Mlkem Fo Reenc Skip (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1345_zk_r1cs_booleanity_omit_v3_attack.py` | `[OK] C1345 ZK R1Cs Booleanity Omit (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1346_ct_div_early_exit_time_v3_attack.py` | `[OK] C1346 CT Div Early Exit Time (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1347_mpc_spdm_vca_downgrade_v3_attack.py` | `[OK] C1347 MPC Spdm Vca Downgrade (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1348_hw_jtag_swd_glitch_v3_attack.py` | `[OK] C1348 HW Jtag Swd Glitch (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1349_exp_http_cl_te_smuggle_v3_attack.py` | `[OK] C1349 EXP Http Cl Te Smuggle (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1350_web3_evm_create2_meta_v3_attack.py` | `[OK] C1350 WEB3 Evm Create2 Meta (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1351_gen_redos_catastrophic_v3_attack.py` | `[OK] C1351 GEN Redos Catastrophic (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1352_rsa_crt_fault_leak_v3_attack.py` | `[OK] C1352 RSA Crt Fault Leak (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1353_ecc_invalid_curve_twist_v3_attack.py` | `[OK] C1353 ECC Invalid Curve Twist (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1354_sym_cbc_padding_oracle_v3_attack.py` | `[OK] C1354 SYM Cbc Padding Oracle (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1355_pqc_mldsa_z_norm_omit_v3_attack.py` | `[OK] C1355 PQC Mldsa Z Norm Omit (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1356_zk_plonk_selector_ovlp_v3_attack.py` | `[OK] C1356 ZK Plonk Selector Ovlp (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1357_ct_stlf_4k_alias_stall_v3_attack.py` | `[OK] C1357 CT Stlf 4K Alias Stall (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1358_mpc_ssh_terrapin_trunc_v3_attack.py` | `[OK] C1358 MPC Ssh Terrapin Trunc (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1359_hw_spi_flash_toctou_v3_attack.py` | `[OK] C1359 HW Spi Flash Toctou (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1360_exp_cache_x_fwd_host_v3_attack.py` | `[OK] C1360 EXP Cache X Fwd Host (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1361_web3_npm_postinstall_rce_v3_attack.py` | `[OK] C1361 WEB3 Npm Postinstall Rce (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1362_gen_hashdos_bucket_col_v3_attack.py` | `[OK] C1362 GEN Hashdos Bucket Col (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1363_rsa_oaep_padding_oracle_v3_attack.py` | `[OK] C1363 RSA Oaep Padding Oracle (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1364_ecc_small_subgroup_confine_v3_attack.py` | `[OK] C1364 ECC Small Subgroup Confine (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1365_sym_ctr_nonce_reuse_v3_attack.py` | `[OK] C1365 SYM Ctr Nonce Reuse (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1366_pqc_ntru_dec_fail_oracle_v3_attack.py` | `[OK] C1366 PQC Ntru Dec Fail Oracle (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1367_zk_groth16_malleability_v3_attack.py` | `[OK] C1367 ZK Groth16 Malleability (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1368_ct_avx512_freq_throttle_v3_attack.py` | `[OK] C1368 CT Avx512 Freq Throttle (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1369_mpc_acme_alpn_san_mis_v3_attack.py` | `[OK] C1369 MPC Acme Alpn San Mis (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1370_hw_emfi_aes_rcon_fault_v3_attack.py` | `[OK] C1370 HW Emfi Aes Rcon Fault (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1371_exp_graphql_alias_batch_v3_attack.py` | `[OK] C1371 EXP Graphql Alias Batch (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1372_web3_lora_weight_backdoor_v3_attack.py` | `[OK] C1372 WEB3 Lora Weight Backdoor (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1373_gen_tmp_symlink_race_v3_attack.py` | `[OK] C1373 GEN Tmp Symlink Race (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1374_rsa_pss_salt_collision_v3_attack.py` | `[OK] C1374 RSA Pss Salt Collision (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1375_ecc_malleable_high_s_v3_attack.py` | `[OK] C1375 ECC Malleable High S (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1376_sym_chacha_poly_reuse_v3_attack.py` | `[OK] C1376 SYM Chacha Poly Reuse (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1377_pqc_bike_mdpc_iter_leak_v3_attack.py` | `[OK] C1377 PQC Bike Mdpc Iter Leak (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1378_zk_fri_query_floor_v3_attack.py` | `[OK] C1378 ZK Fri Query Floor (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1379_ct_zero_mul_fastpath_v3_attack.py` | `[OK] C1379 CT Zero Mul Fastpath (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1380_mpc_kerberos_rc4_down_v3_attack.py` | `[OK] C1380 MPC Kerberos Rc4 Down (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1381_hw_efuse_partial_blow_v3_attack.py` | `[OK] C1381 HW Efuse Partial Blow (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1382_exp_jwt_jku_ssrf_jwk_v3_attack.py` | `[OK] C1382 EXP Jwt Jku Ssrf Jwk (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1383_web3_evm_tx_origin_phish_v3_attack.py` | `[OK] C1383 WEB3 Evm Tx Origin Phish (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1384_gen_int_min_abs_ovf_v3_attack.py` | `[OK] C1384 GEN Int Min Abs Ovf (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1385_rsa_wiener_small_d_v3_attack.py` | `[OK] C1385 RSA Wiener Small D (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1386_ecc_minerva_k_bitlen_v3_attack.py` | `[OK] C1386 ECC Minerva K Bitlen (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1387_sym_aes_xts_tweak_reuse_v3_attack.py` | `[OK] C1387 SYM Aes Xts Tweak Reuse (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1388_pqc_slhdsa_wots_checksum_v3_attack.py` | `[OK] C1388 PQC Slhdsa Wots Checksum (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1389_zk_plookup_table_dedup_v3_attack.py` | `[OK] C1389 ZK Plookup Table Dedup (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1390_ct_portsmash_btb_smt_v3_attack.py` | `[OK] C1390 CT Portsmash Btb Smt (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1391_mpc_wireguard_cookie_skip_v3_attack.py` | `[OK] C1391 MPC Wireguard Cookie Skip (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1392_hw_pcie_acs_p2p_dma_v3_attack.py` | `[OK] C1392 HW Pcie Acs P2P Dma (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1393_exp_h2c_upgrade_smuggle_v3_attack.py` | `[OK] C1393 EXP H2C Upgrade Smuggle (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1394_web3_erc4626_first_dep_v3_attack.py` | `[OK] C1394 WEB3 Erc4626 First Dep (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1395_gen_yaml_python_obj_rce_v3_attack.py` | `[OK] C1395 GEN Yaml Python Obj Rce (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1396_rsa_hastad_broadcast_v3_attack.py` | `[OK] C1396 RSA Hastad Broadcast (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1397_ecc_ladderleak_fourier_v3_attack.py` | `[OK] C1397 ECC Ladderleak Fourier (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1398_sym_poly1305_carry_wrap_v3_attack.py` | `[OK] C1398 SYM Poly1305 Carry Wrap (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1399_pqc_kyber_ek_coeff_ovf_v3_attack.py` | `[OK] C1399 PQC Kyber Ek Coeff Ovf (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1400_zk_circom_unassigned_out_v3_attack.py` | `[OK] C1400 ZK Circom Unassigned Out (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1401_ct_spectre_bti_history_v3_attack.py` | `[OK] C1401 CT Spectre Bti History (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1402_mpc_tls13_psk_binder_tr_v3_attack.py` | `[OK] C1402 MPC Tls13 Psk Binder Tr (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1403_hw_rom_memcmp_glitch_v3_attack.py` | `[OK] C1403 HW Rom Memcmp Glitch (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1404_exp_websocket_cswsh_v3_attack.py` | `[OK] C1404 EXP Websocket Cswsh (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1405_web3_mcp_elicitation_inj_v3_attack.py` | `[OK] C1405 WEB3 Mcp Elicitation Inj (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1406_gen_unicode_nfkc_auth_v3_attack.py` | `[OK] C1406 GEN Unicode Nfkc Auth (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1407_rsa_fermat_close_primes_v3_attack.py` | `[OK] C1407 RSA Fermat Close Primes (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1408_ecc_glv_scalar_fault_v3_attack.py` | `[OK] C1408 ECC Glv Scalar Fault (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1409_sym_sha256_len_ext_v3_attack.py` | `[OK] C1409 SYM Sha256 Len Ext (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1410_pqc_dilithium_c_bias_v3_attack.py` | `[OK] C1410 PQC Dilithium C Bias (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1411_zk_halo2_advice_pad_v3_attack.py` | `[OK] C1411 ZK Halo2 Advice Pad (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1412_ct_nan_boxing_type_time_v3_attack.py` | `[OK] C1412 CT Nan Boxing Type Time (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1413_mpc_quic_vn_downgrade_v3_attack.py` | `[OK] C1413 MPC Quic Vn Downgrade (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1414_hw_laser_cswap_fault_v3_attack.py` | `[OK] C1414 HW Laser Cswap Fault (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1415_exp_ssrf_ipv6_mapped_v3_attack.py` | `[OK] C1415 EXP Ssrf Ipv6 Mapped (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1416_web3_delegatecall_slot_v3_attack.py` | `[OK] C1416 WEB3 Delegatecall Slot (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1417_gen_kdf_mem_downgrade_v3_attack.py` | `[OK] C1417 GEN Kdf Mem Downgrade (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1418_rsa_common_modulus_ext_v3_attack.py` | `[OK] C1418 RSA Common Modulus Ext (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1419_ecc_brainpool_a_mismatch_v3_attack.py` | `[OK] C1419 ECC Brainpool A Mismatch (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1420_sym_hmac_long_key_skip_v3_attack.py` | `[OK] C1420 SYM Hmac Long Key Skip (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1421_pqc_falcon_cov_trapdoor_v3_attack.py` | `[OK] C1421 PQC Falcon Cov Trapdoor (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1422_zk_stark_deep_ali_z_v3_attack.py` | `[OK] C1422 ZK Stark Deep Ali Z (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1423_ct_cache_bank_4k_conf_v3_attack.py` | `[OK] C1423 CT Cache Bank 4K Conf (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1424_mpc_noise_ik_kci_leak_v3_attack.py` | `[OK] C1424 MPC Noise Ik Kci Leak (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1425_hw_trustzone_ns_toctou_v3_attack.py` | `[OK] C1425 HW Trustzone Ns Toctou (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1426_exp_tomcat_semicolon_norm_v3_attack.py` | `[OK] C1426 EXP Tomcat Semicolon Norm (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1427_web3_slsa_mat_subst_v3_attack.py` | `[OK] C1427 WEB3 Slsa Mat Subst (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1428_gen_csprng_fork_pid_v3_attack.py` | `[OK] C1428 GEN Csprng Fork Pid (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1429_rsa_roca_subgroup_screen_v3_attack.py` | `[OK] C1429 RSA Roca Subgroup Screen (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1430_ecc_ed448_cofactor4_v3_attack.py` | `[OK] C1430 ECC Ed448 Cofactor4 (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1431_sym_siphash_round_weak_v3_attack.py` | `[OK] C1431 SYM Siphash Round Weak (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1432_pqc_frodokem_seeda_reuse_v3_attack.py` | `[OK] C1432 PQC Frodokem Seeda Reuse (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1433_zk_groth16_tau_leak_v3_attack.py` | `[OK] C1433 ZK Groth16 Tau Leak (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1434_ct_stride_prefetch_leak_v3_attack.py` | `[OK] C1434 CT Stride Prefetch Leak (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1435_mpc_oauth_dpop_ath_omit_v3_attack.py` | `[OK] C1435 MPC Oauth Dpop Ath Omit (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1436_hw_riscv_mprv_escalate_v3_attack.py` | `[OK] C1436 HW Riscv Mprv Escalate (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1437_exp_oauth_redirect_open_v3_attack.py` | `[OK] C1437 EXP Oauth Redirect Open (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1438_web3_mcp_tool_rug_pull_v3_attack.py` | `[OK] C1438 WEB3 Mcp Tool Rug Pull (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1439_gen_crime_breach_comp_v3_attack.py` | `[OK] C1439 GEN Crime Breach Comp (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1440_rsa_multiprime_unbalanced_v3_attack.py` | `[OK] C1440 RSA Multiprime Unbalanced (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1441_ecc_ed25519_small_order_v3_attack.py` | `[OK] C1441 ECC Ed25519 Small Order (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1442_sym_cbc_mac_var_len_v3_attack.py` | `[OK] C1442 SYM Cbc Mac Var Len (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1443_pqc_mceliece_bm_timing_v3_attack.py` | `[OK] C1443 PQC Mceliece Bm Timing (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1444_zk_pasta_field_wrap_v3_attack.py` | `[OK] C1444 ZK Pasta Field Wrap (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1445_ct_hamming_dist_reg_v3_attack.py` | `[OK] C1445 CT Hamming Dist Reg (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1446_mpc_saml_slo_unauth_v3_attack.py` | `[OK] C1446 MPC Saml Slo Unauth (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1447_hw_tpm_s3_pcr_reset_v3_attack.py` | `[OK] C1447 HW Tpm S3 Pcr Reset (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1448_exp_saml_xsw_wrapping_v3_attack.py` | `[OK] C1448 EXP Saml Xsw Wrapping (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1449_web3_rag_indirect_inj_v3_attack.py` | `[OK] C1449 WEB3 Rag Indirect Inj (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1450_gen_ntp_stepback_ttl_v3_attack.py` | `[OK] C1450 GEN Ntp Stepback Ttl (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1451_rsa_blinding_omission_v3_attack.py` | `[OK] C1451 RSA Blinding Omission (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1452_ecc_bls_rogue_key_pop_v3_attack.py` | `[OK] C1452 ECC Bls Rogue Key Pop (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1453_sym_hkdf_salt_omission_v3_attack.py` | `[OK] C1453 SYM Hkdf Salt Omission (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1454_pqc_hybrid_kem_combiner_v3_attack.py` | `[OK] C1454 PQC Hybrid Kem Combiner (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1455_zk_kzg_degree_bound_v3_attack.py` | `[OK] C1455 ZK Kzg Degree Bound (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1456_ct_spectre_v1_nospec_v3_attack.py` | `[OK] C1456 CT Spectre V1 Nospec (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1457_mpc_dkg_rogue_key_bias_v3_attack.py` | `[OK] C1457 MPC Dkg Rogue Key Bias (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1458_hw_sev_tdx_rollback_v3_attack.py` | `[OK] C1458 HW Sev Tdx Rollback (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1459_exp_cors_null_acac_v3_attack.py` | `[OK] C1459 EXP Cors Null Acac (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1460_web3_pickle_weight_rce_v3_attack.py` | `[OK] C1460 WEB3 Pickle Weight Rce (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1461_gen_weak_prng_seed_v3_attack.py` | `[OK] C1461 GEN Weak Prng Seed (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1462_rsa_pkcs1_bleichenbacher_v3_attack.py` | `[OK] C1462 RSA Pkcs1 Bleichenbacher (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1463_ecc_x25519_all_zero_v3_attack.py` | `[OK] C1463 ECC X25519 All Zero (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1464_sym_aead_key_commit_v3_attack.py` | `[OK] C1464 SYM Aead Key Commit (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1465_pqc_lms_ots_state_reuse_v3_attack.py` | `[OK] C1465 PQC Lms Ots State Reuse (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1466_zk_hypernova_crossterm_v3_attack.py` | `[OK] C1466 ZK Hypernova Crossterm (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1467_ct_branchy_mont_ladder_v3_attack.py` | `[OK] C1467 CT Branchy Mont Ladder (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1468_mpc_feldman_vss_subst_v3_attack.py` | `[OK] C1468 MPC Feldman Vss Subst (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1469_hw_arm_cca_token_sub_v3_attack.py` | `[OK] C1469 HW Arm Cca Token Sub (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1470_exp_imdsv1_ssrf_exfil_v3_attack.py` | `[OK] C1470 EXP Imdsv1 Ssrf Exfil (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1471_web3_gha_prt_artifact_v3_attack.py` | `[OK] C1471 WEB3 Gha Prt Artifact (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1472_gen_path_canon_bypass_v3_attack.py` | `[OK] C1472 GEN Path Canon Bypass (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1473_rsa_mgf1_truncation_v3_attack.py` | `[OK] C1473 RSA Mgf1 Truncation (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1474_ecc_sm2_cross_curve_v3_attack.py` | `[OK] C1474 ECC Sm2 Cross Curve (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1475_sym_gcm_non96_iv_v3_attack.py` | `[OK] C1475 SYM Gcm Non96 Iv (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1476_pqc_ckks_approx_key_rec_v3_attack.py` | `[OK] C1476 PQC Ckks Approx Key Rec (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1477_zk_zkvm_mem_timestamp_v3_attack.py` | `[OK] C1477 ZK Zkvm Mem Timestamp (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1478_ct_aes_ttable_cache_v3_attack.py` | `[OK] C1478 CT Aes Ttable Cache (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1479_mpc_dnssec_ds_strip_v3_attack.py` | `[OK] C1479 MPC Dnssec Ds Strip (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1480_hw_rsa_window_flush_rel_v3_attack.py` | `[OK] C1480 HW Rsa Window Flush Rel (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1481_exp_k8s_sa_jwt_aud_v3_attack.py` | `[OK] C1481 EXP K8S Sa Jwt Aud (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1482_web3_x509_name_constr_v3_attack.py` | `[OK] C1482 WEB3 X509 Name Constr (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1483_gen_zip_bomb_ratio_v3_attack.py` | `[OK] C1483 GEN Zip Bomb Ratio (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1484_rsa_manger_b_oracle_v3_attack.py` | `[OK] C1484 RSA Manger B Oracle (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1485_ecc_rfc9380_dst_collision_v3_attack.py` | `[OK] C1485 ECC Rfc9380 Dst Collision (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1486_sym_domain_suffix_ext_v3_attack.py` | `[OK] C1486 SYM Domain Suffix Ext (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1487_pqc_bfv_noise_overflow_v3_attack.py` | `[OK] C1487 PQC Bfv Noise Overflow (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1488_zk_fiat_shamir_grind_v3_attack.py` | `[OK] C1488 ZK Fiat Shamir Grind (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1489_ct_compiler_o2_branch_v3_attack.py` | `[OK] C1489 CT Compiler O2 Branch (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1490_mpc_pqxdh_opk_exhaust_v3_attack.py` | `[OK] C1490 MPC Pqxdh Opk Exhaust (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1491_hw_spectre_rsb_under_v3_attack.py` | `[OK] C1491 HW Spectre Rsb Under (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1492_exp_rpki_roa_maxlen_v3_attack.py` | `[OK] C1492 EXP Rpki Roa Maxlen (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1493_web3_dep_confusion_reg_v3_attack.py` | `[OK] C1493 WEB3 Dep Confusion Reg (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1494_gen_xml_xxe_entity_v3_attack.py` | `[OK] C1494 GEN Xml Xxe Entity (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1495_rsa_dp_small_crt_v3_attack.py` | `[OK] C1495 RSA Dp Small Crt (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1496_ecc_ed25519ph_dom2_split_v3_attack.py` | `[OK] C1496 ECC Ed25519Ph Dom2 Split (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1497_sym_dte_db_frequency_v3_attack.py` | `[OK] C1497 SYM Dte Db Frequency (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1498_pqc_mldsa_ctx_stripping_v3_attack.py` | `[OK] C1498 PQC Mldsa Ctx Stripping (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1499_zk_evm_precompile_oog_v3_attack.py` | `[OK] C1499 ZK Evm Precompile Oog (v3) Attack & Hardened Guard: verified PASS` |
| `challenges/c1500_ct_ieee754_subnormal_v3_attack.py` | `[OK] C1500 CT Ieee754 Subnormal (v3) Attack & Hardened Guard: verified PASS` |
