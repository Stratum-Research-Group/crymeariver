# Proper Challenges Results

Generated automatically by `challenges/run_all.py` at `45a029c` (2026-12-11 07:43 UTC).

| Script | Observed Output |
| :--- | :--- |
| `challenges/c1_caesar_chi_squared_break.py` | `[OK] c1_caesar_chi_squared_break: shift_recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c2_atbash_involution_break.py` | `[OK] c2_atbash_involution_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c3_rot13_self_inverse_break.py` | `[OK] c3_rot13_self_inverse_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c4_polybius_square_break.py` | `[OK] c4_polybius_square_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c5_hill_cipher_kpa_break.py` | `[OK] c5_hill_cipher_kpa_break: hill_recovered=20/20, aes128_ctrl=0/20` |
| `challenges/c6_affine_cipher_kpa_break.py` | `[OK] c6_affine_cipher_kpa_break: affine_recovered=20/20, aes128_ctrl=0/20` |
| `challenges/c7_vigenere_ic_break.py` | `[OK] c7_vigenere_ic_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c8_columnar_transposition_break.py` | `[OK] c8_columnar_transposition_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c9_rail_fence_cipher_break.py` | `[OK] c9_rail_fence_cipher_break: recovered=20/20, chacha20_ctrl=0/20` |
| `challenges/c10_substitution_cipher_bigram_break.py` | `[OK] c10_substitution_cipher_bigram_break: recovered=5/5, chacha20_ctrl=0/5` |
| `challenges/c11_playfair_digraph_symmetry_break.py` | `[OK] c11_playfair_digraph_symmetry_break: distinguished=20/20, aes128_ctrl=0/20` |
| `challenges/c12_differential_privacy_clip_norm_guard.py` | `[OK] C12 Differential Privacy Gradient L2-Clipping Guard: verified PASS` |
| `challenges/c13_mxss_parser_differential.py` | `[OK] C13: OK` |
| `challenges/c14_cbc_bitflip.py` | `[OK] C35 AES-CBC Bit-Flipping: 20/20 forged, aesgcm_ctrl=0/20 (1.3 ms)` |
| `challenges/c15_aes_ecb_distinguisher.py` | `[OK] C42 AES-ECB IND-CPA Distinguisher: 50/50 distinguished, cbc_ctrl=0/50 PASS (1.4 ms)` |
| `challenges/c16_aes_ctr_bitflip_privilege.py` | `[OK] c16_aes_ctr_bitflip_privilege: ctr_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c17_ecb_block_reordering.py` | `[OK] c17_ecb_block_reordering: ecb_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c18_cbc_tail_truncation_forgery.py` | `[OK] c18_cbc_tail_truncation_forgery: cbc_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c19_xtea_reduced_round_diff.py` | `[OK] c19_xtea_reduced_round_diff: distinguished=20/20, full64_ctrl=0/20` |
| `challenges/c20_feistel_slide_attack_distinguisher.py` | `[OK] c20_feistel_slide_attack_distinguisher: slid_hits=20/20, distinct_rk_ctrl=0/20` |
| `challenges/c21_speck_reduced_round_diff.py` | `[OK] c21_speck_reduced_round_diff: distinguished=20/20, full22_ctrl=0/20` |
| `challenges/c22_aes_cbc_iv_reuse_prefix_leak.py` | `[OK] c22_aes_cbc_iv_reuse_prefix_leak: distinguished=20/20, rand_iv_ctrl=0/20` |
| `challenges/c23_aes_ecb_known_block_dictionary.py` | `[OK] c23_aes_ecb_known_block_dictionary: decoded=20/20, aesgcm_ctrl=0/20` |
| `challenges/c24_openpgp_efail_cfb_malleability.py` | `[OK] c24_openpgp_efail_cfb_malleability: forged_cfb=20/20, aead_ctrl=0/20` |
| `challenges/c25_aes128_related_key_1r.py` | `[OK] c25_aes128_related_key_1r: collided_1r=20/20, aes128_10r_ctrl=0/20` |
| `challenges/c26_aes_cbc_zero_iv_prefix_leak.py` | `[OK] c26_aes_cbc_zero_iv_prefix_leak: leaked_zero_iv=20/20, rand_iv_ctrl=0/20` |
| `challenges/c27_ecb_cookie_block_splicing.py` | `[OK] c27_ecb_cookie_block_splicing: forged_ecb=20/20, aesgcm_ctrl=0/20` |
| `challenges/c28_format_preserving_ff1_small_domain_cycle.py` | `[OK] c28_format_preserving_ff1_small_domain_cycle: static_tweak_recovered=20/20, per_record_tweak_ctrl=0/20 PASS` |
| `challenges/c29_aes_impossible_differential_4round_distinguisher.py` | `[OK] c29_aes_impossible_differential_4round_distinguisher: 2-round MDS impossible-zero hits=0/200 vs random_ctrl=9/200 PASS` |
| `challenges/c30_ssh_cbc_plaintext_recovery_cpni_2008.py` | `[OK] c30_ssh_cbc_plaintext_recovery_cpni_2008: SSH-CBC length oracle leaked MSB via disconnect distinguisher, AEAD/EtM fix rejects PASS` |
| `challenges/c31_differential_privacy_laplace_float_snap.py` | `[OK] c31_differential_privacy_laplace_float_snap: float_drift=5/5, discrete_ctrl=0/5 PASS` |
| `challenges/c32_quantum_simon_even_mansour_period_recovery.py` | `[OK] c32_quantum_simon_even_mansour_period_recovery: recovered 16-bit Even-Mansour keys (k1=0xbeef, k2=0xcafe) in 15 Simon queries PASS` |
| `challenges/c33_openpgp_efail_cfb_malleability_gadget.py` | `[OK] c33_openpgp_efail_cfb_malleability_gadget: injected 16-byte HTML gadget via CFB XOR; mandatory MDC/AEAD tag check rejects PASS` |
| `challenges/c34_faest_vole_consistency_guard.py` | `[OK] C34 FAEST AES-VOLE Consistency Verifier (FIPS 197 + GF(2^128) VOLE): PASS` |
| `challenges/c35_aes_cbc_bit_flipping_iv_attack.py` | `[OK] C35: OK` |
| `challenges/c36_cbc_padding_oracle.py` | `[OK] C18 AES-CBC Padding Oracle: 10/10 recovered, etm_ctrl=0/10 (201.2 ms)` |
| `challenges/c37_aes_ecb_byte_at_a_time.py` | `[OK] c37_aes_ecb_byte_at_a_time: ecb_recovered=10/10, cbc_rand_iv_ctrl=0/10` |
| `challenges/c38_aes_cbc_iv_equals_key.py` | `[OK] c38_aes_cbc_iv_equals_key: key_recovered=20/20, rand_iv_ctrl=0/20` |
| `challenges/c39_aes_ecb_cut_and_paste.py` | `[OK] c39_aes_ecb_cut_and_paste: ecb_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c40_aes_ecb_random_prefix_oracle.py` | `[OK] c40_aes_ecb_random_prefix_oracle: ecb_recovered=10/10, cbc_rand_iv_ctrl=0/10` |
| `challenges/c41_ctr_many_time_pad_crack.py` | `[OK] c41_ctr_many_time_pad_crack: reused_nonce_recovered=10/10, unique_nonce_ctrl=0/10` |
| `challenges/c42_mitm_double_aes.py` | `[OK] c42_mitm_double_aes: mitm_recovered=10/10 (2x12-bit), aes128_ctrl=0/10` |
| `challenges/c43_aes_cfb_bitflip_forgery.py` | `[OK] c43_aes_cfb_bitflip_forgery: cfb_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c44_aes_ofb_iv_reuse.py` | `[OK] c44_aes_ofb_iv_reuse: reused_iv_recovered=20/20, unique_iv_ctrl=0/20` |
| `challenges/c45_feistel_2round_kpa_break.py` | `[OK] c45_feistel_2round_kpa_break: feistel2_recovered=20/20, aes128_ctrl=0/20` |
| `challenges/c46_aes_cbc_chosen_iv_distinguisher.py` | `[OK] c46_aes_cbc_chosen_iv_distinguisher: distinguished=20/20, rand_iv_ctrl=0/20` |
| `challenges/c47_des_weak_key_involution.py` | `[OK] c47_des_weak_key_involution: involutions=20/20, aes128_ctrl=0/20` |
| `challenges/c48_aes_cbc_iv_first_block_forge.py` | `[OK] c48_aes_cbc_iv_first_block_forge: cbc_forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c49_tea_equivalent_keys_property.py` | `[OK] c49_tea_equivalent_keys_property: collided=20/20, aes128_ctrl=0/20` |
| `challenges/c50_aes128_4round_square_attack.py` | `[OK] c50_aes128_4round_square_attack: recovered_4r=5/5, aes128_10r_ctrl=0/5` |
| `challenges/c51_aes_ecb_penguin_structural_leak.py` | `[OK] c51_aes_ecb_penguin_structural_leak: ECB leaked 64/64 silhouette pixels (2 unique blocks), CTR fix produced 64/64 unique blocks PASS` |
| `challenges/c52_pgp_efail_cfb_malleability_exfiltration.py` | `[OK] c52_pgp_efail_cfb_malleability_exfiltration: cfb_spliced=5/5, aead_ctrl=0/5 PASS` |
| `challenges/c53_erc4337_paymaster_malleability_guard.py` | `[OK] C53 ERC-4337 Paymaster Low-S Malleability Guard: verified PASS` |
| `challenges/c54_erc4337_valid_until_after_guard.py` | `[OK] C54 ERC-4337 EntryPoint Time-Range Guard: verified PASS` |
| `challenges/c55_mt19937_clone.py` | `[OK] C21 MT19937 State Clone: 100/100 future 32-bit outputs predicted, csprng_ctrl=0/100 (8.72 ms)` |
| `challenges/c56_rc4_second_byte_bias.py` | `[OK] c56_rc4_second_byte_bias: rc4_recovered=5/5 (samples=20000), chacha20_ctrl=0/5` |
| `challenges/c57_otp_crib_drag_recovery.py` | `[OK] c57_otp_crib_drag_recovery: reused_recovered=20/20, true_otp_ctrl=0/20` |
| `challenges/c58_chacha20_counter_overlap_reuse.py` | `[OK] c58_chacha20_counter_overlap_reuse: recovered=20/20, distinct_nonce_ctrl=0/20` |
| `challenges/c59_chacha20_2round_diff.py` | `[OK] c59_chacha20_2round_diff: distinguished_2r=5/5, full_20r_ctrl=0/5` |
| `challenges/c60_salsa20_differential_bias_3round_distinguisher.py` | `[OK] c60_salsa20_differential_bias_3round_distinguisher: reduced Salsa20/1 zero-diff=200/200, Salsa20/20 ctrl=0/200 PASS` |
| `challenges/c61_berlekamp_massey_lfsr_keystream_recovery.py` | `[OK] c61_berlekamp_massey_lfsr_keystream_recovery: synthesized degree-16 LFSR from 32 bits, predicted 100/100 future bits PASS` |
| `challenges/c62_rc4_fluhrer_mantin_shamir_key_bias.py` | `[OK] c62_rc4_fluhrer_mantin_shamir_key_bias: RC4 Z2==0 count=107/12000 (~2/256) vs uniform_ctrl=46/12000 (~1/256) PASS` |
| `challenges/c63_dual_ec_drbg_backdoor_state_recovery.py` | `[OK] c63_dual_ec_drbg_backdoor_state_recovery: trapdoor e=31337 recovered exact next state s1=1872393824 and predicted future output r1 from single r0; Hash_DRBG mitigates PASS` |
| `challenges/c64_erc4337_paymaster_domain_guard.py` | `[OK] C64: OK` |
| `challenges/c65_csprng_fork_pid_prediction_attack.py` | `[OK] C65: OK` |
| `challenges/c66_chacha20_nonce_reuse_xor_stream_attack.py` | `[OK] C66: OK` |
| `challenges/c67_truncated_lcg_crack.py` | `[OK] c67_truncated_lcg_crack: lcg48_cracked=10/10, csprng_ctrl=0/10` |
| `challenges/c68_repeating_key_xor_crack.py` | `[OK] c68_repeating_key_xor_crack: xor_recovered=10/10, chacha20_ctrl=0/10` |
| `challenges/c69_xorshift32_state_inversion.py` | `[OK] c69_xorshift32_state_inversion: cracked=20/20, csprng_ctrl=0/20` |
| `challenges/c70_lfsr_berlekamp_massey.py` | `[OK] c70_lfsr_berlekamp_massey: lfsr32_cracked=20/20, chacha20_ctrl=0/20` |
| `challenges/c71_rc4_weak_iv_fms_bias.py` | `[OK] c71_rc4_weak_iv_fms_bias: rc4_recovered=5/5, chacha20_ctrl=0/5` |
| `challenges/c72_erc4626_first_depositor_inflation.py` | `[OK] C72: OK` |
| `challenges/c73_birthday_collision.py` | `[OK] C70 Birthday Collision (32-bit SHA-256): collision found in 9534 hashes PASS, full_256_ctrl=0 (5.7 ms)` |
| `challenges/c74_shake256_xof_domain_sep.py` | `[OK] c74_shake256_xof_domain_sep: raw_prefix_collision=20/20, domain_sep_collision=0/20` |
| `challenges/c75_sha512_256_distinct_iv.py` | `[OK] c75_sha512_256_distinct_iv: distinct_from_trunc_sha512=20/20` |
| `challenges/c76_fips202_sha3_shake256_conformance.py` | `[OK] c76_fips202_sha3_shake256_conformance: SHA3-256 & SHAKE256 matched NIST FIPS 202 empty vectors PASS` |
| `challenges/c77_rfc7693_blake2b_blake2s_conformance.py` | `[OK] c77_rfc7693_blake2b_blake2s_conformance: BLAKE2b & BLAKE2s matched RFC 7693 'abc' vectors PASS` |
| `challenges/c78_slhdsa_fors_tree_collision_guard.py` | `[OK] C78 SLH-DSA FORS Tree-Index Domain Guard: verified PASS` |
| `challenges/c79_sha1_space_probes.py` | `[OK] C25 Space Probes: diff(1r=2.9/32, 80r=80.4/160) | ANF deg(1r=6, 4r=8/8) | Grover(N=1024)=25 iters, p=0.999, ctrl_p=0.0010 (38.4 ms)` |
| `challenges/c80_sha3_sponge_immunity.py` | `[OK] C84 SHA3-256 Sponge Length-Extension Immunity: forged=0/20 PASS (0.1 ms)` |
| `challenges/c81_merkle_inclusion_proof.py` | `[OK] c81_merkle_inclusion_proof: valid=16/16, tampered_sib_bypass=0/16, wrong_leaf_bypass=0/16` |
| `challenges/c82_blake2b_keyed_mac.py` | `[OK] c82_blake2b_keyed_mac: valid=20/20, cross_person_eq=0/20, tamper_bypass=0/20` |
| `challenges/c83_hmac_sha3_256_integrity.py` | `[OK] c83_hmac_sha3_256_integrity: valid=20/20 (32B), msg_bypass=0/20, tag_bypass=0/20` |
| `challenges/c84_cbcmac_length_extension.py` | `[OK] c84_cbcmac_length_extension: forged=20/20, hmac_ctrl=0/20` |
| `challenges/c85_md_chosen_prefix_collision.py` | `[OK] c85_md_chosen_prefix_collision: collided=10/10 (24-bit), sha256_ctrl=0/10` |
| `challenges/c86_sha256_xor_mac_forgery.py` | `[OK] c86_sha256_xor_mac_forgery: forged=20/20, hmac_ctrl=0/20` |
| `challenges/c87_sha256_concat_field_confusion.py` | `[OK] c87_sha256_concat_field_confusion: collided=20/20, len_prefix_ctrl=0/20` |
| `challenges/c88_nonce_birthday_collision_bound.py` | `[OK] c88_nonce_birthday_collision_bound: collided_24bit=10/10, xchacha_192bit_ctrl=0/10` |
| `challenges/c89_handshake_transcript_downgrade.py` | `[OK] c89_handshake_transcript_downgrade: downgraded=20/20, transcript_hash_ctrl=0/20` |
| `challenges/c90_lattice_sis_small_modulus_collision.py` | `[OK] c90_lattice_sis_small_modulus_collision: collided_sis=5/5, sha256_ctrl=0/5` |
| `challenges/c91_poseidon_sponge_capacity_overwrite_collision.py` | `[OK] c91_poseidon_sponge_capacity_overwrite_collision: capacity-lane overwrite forged instant 2-block collision, rate-only fix prevents PASS` |
| `challenges/c92_merkle_damgard_herding_nostradamus.py` | `[OK] c487_merkle_damgard_herding_nostradamus_attack: herded post-event prefix into pre-committed H=0xdd3 via 16-leaf diamond PASS` |
| `challenges/c93_polyglot_collision_dual_execution_branch.py` | `[OK] c93_polyglot_collision_dual_execution_branch: two opposite payloads shared exact weak-MD digest, SHA-256 fix separates PASS` |
| `challenges/c94_joux_multicollision_2k_collisions_in_k_steps.py` | `[OK] c94_joux_multicollision_2k_collisions_in_k_steps: built 2^16=65536 multicollision in 16 steps (256/256 sampled match 0xb48), SHA-256 fix 256/256 unique PASS` |
| `challenges/c95_wycheproof_rsa_pss_sha256_conformance.py` | `[OK] c95_wycheproof_rsa_pss_sha256_conformance: OpenSSL RSA-2048 PSS-SHA256 verified & rejected tamper PASS` |
| `challenges/c96_wycheproof_rsa_oaep_sha256_conformance.py` | `[OK] c96_wycheproof_rsa_oaep_sha256_conformance: OpenSSL RSA-2048 OAEP-SHA256 verified & rejected flip PASS` |
| `challenges/c97_eip712_salt_domain_collision_guard.py` | `[OK] C97: OK` |
| `challenges/c98_aes_gcm_non96_iv_collision_attack.py` | `[OK] C98: OK` |
| `challenges/c99_hash_domain_suffix_extension_attack.py` | `[OK] C99: OK` |
| `challenges/c100_delegatecall_storage_collision_attack.py` | `[OK] C100: OK` |
| `challenges/c101_cbc_mac_variable_length_extension_attack.py` | `[OK] C101: OK` |
| `challenges/c102_blake2s_tree_node_depth_confusion_attack.py` | `[OK] C102: OK` |
| `challenges/c103_hashdos_bucket_collision_attack.py` | `[OK] C103: OK` |
| `challenges/c104_sha256_merkle_second_preimage_attack.py` | `[OK] C104: OK` |
| `challenges/c105_hash_length_extension.py` | `[OK] C22 SHA-256 Length-Extension: 20/20 forged, hmac_ctrl=0/20 (6.45 ms)` |
| `challenges/c106_joux_multicollision.py` | `[OK] c106_joux_multicollision: 16way_multicollisions=10/10, sha256_ctrl=0/10` |
| `challenges/c107_crc32_linearity_forgery.py` | `[OK] c107_crc32_linearity_forgery: crc32_forged=20/20, sha256_ctrl=0/20` |
| `challenges/c108_crc16_linearity_patch.py` | `[OK] c108_crc16_linearity_patch: forged=20/20, sha256_ctrl=0/20` |
| `challenges/c109_merkle_tree_odd_leaf_duplication.py` | `[OK] c109_merkle_tree_odd_leaf_duplication: collided=20/20, safe_merkle_ctrl=0/20` |
| `challenges/c110_frozen_heart_fiat_shamir.py` | `[OK] c110_frozen_heart_fiat_shamir: forged=20/20, bound_transcript_ctrl=0/20` |
| `challenges/c111_sha1_shambles_chosen_prefix_cert_collision.py` | `[OK] c111_sha1_shambles_chosen_prefix_cert_collision: predictable serial allowed chosen-prefix cert collision, 64-bit CSPRNG serial + SHA-256 fix blocks PASS` |
| `challenges/c112_scrypt_vs_sha256.py` | `[OK] C87 Scrypt Memory-Hard vs SHA-256: unsalted_unique=1/20, scrypt_unique=5/5 (avg=39.0 ms) PASS (195.1 ms)` |
| `challenges/c113_truncated_kdf_key_collision.py` | `[OK] c113_truncated_kdf_key_collision: collided_16bit=5/5, full_256bit_ctrl=0/5` |
| `challenges/c114_starknet_cairo_pedersen_shift_point.py` | `[OK] c114_starknet_cairo_pedersen_shift_point: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding verified PASS` |
| `challenges/c115_rfc6070_pbkdf2_hmac_sha1_conformance.py` | `[OK] c115_rfc6070_pbkdf2_hmac_sha1_conformance: hashlib PBKDF2-HMAC-SHA1 matched RFC 6070 §2 byte-for-byte PASS` |
| `challenges/c116_rfc4231_hmac_sha256_conformance.py` | `[OK] c116_rfc4231_hmac_sha256_conformance: HMAC-SHA256 matched RFC 4231 Test Case 1 byte-for-byte PASS` |
| `challenges/c117_vrf_ecvrf_uniqueness_determinism_check.py` | `[OK] c117_vrf_ecvrf_uniqueness_determinism_check: ECVRF deterministic uniqueness verified across identical & distinct inputs PASS` |
| `challenges/c118_sd_jwt_vc_sd_hash_guard.py` | `[OK] C118 SD-JWT-VC Salt & sd_hash Binding Guard: verified PASS` |
| `challenges/c119_spiffe_jwt_svid_aud_exp_guard.py` | `[OK] C119 SPIFFE JWT-SVID aud & exp Guard: verified PASS` |
| `challenges/c120_weak_kdf_vs_pbkdf2.py` | `[OK] C40 Weak KDF vs PBKDF2: SHA-256 10k crack=0.6 ms, PBKDF2(100k) 1-guess=10.1 ms (est 10k=101s) PASS (10.8 ms)` |
| `challenges/c121_merkle_second_preimage.py` | `[OK] C49 Merkle Second-Preimage: naive_forged=1/1 PASS, rfc6962_ctrl=0/1 (0.0 ms)` |
| `challenges/c122_jwt_key_confusion.py` | `[OK] C50 JWT Key-Confusion: alg_none=forged, rs256_to_hs256=forged PASS, allowlist_ctrl=0/2 (7.9 ms)` |
| `challenges/c123_hkdf_domain_separation.py` | `[OK] C52 HKDF Domain Separation: omitted_info_collision=1/1 PASS, domain_sep_ctrl=0/1 (3.7 ms)` |
| `challenges/c124_cbcmac_forgery.py` | `[OK] C71 CBC-MAC Variable-Length Forgery: 20/20 forged PASS, hmac_ctrl=0/20 (0.9 ms)` |
| `challenges/c125_hkdf_entropy_extract.py` | `[OK] C94 HKDF Entropy Extraction: 100/100 unique PRKs, mean_byte=127.5/255 PASS (0.7 ms)` |
| `challenges/c126_hmac_short_key_bruteforce.py` | `[OK] c126_hmac_short_key_bruteforce: weak16_recovered=1/1 (attempts=43637), strong256_hits=0/256` |
| `challenges/c127_pbkdf2_salt_reuse.py` | `[OK] c127_pbkdf2_salt_reuse: fixed_salt_unique=1/20, random_salt_unique=20/20` |
| `challenges/c128_hkdf_expand_limit.py` | `[OK] c128_hkdf_expand_limit: max_8160B_ok=1/1, over_8161B_rejected=1/1` |
| `challenges/c129_hmac_truncation_forgery.py` | `[OK] c129_hmac_truncation_forgery: 8bit_forged=1/1 (attempts=89), 512bit_forged=0/256` |
| `challenges/c130_hkdf_expand_equivalence.py` | `[OK] c130_hkdf_expand_equivalence: exact_match=20/20, diff_salt_collision=0/20` |
| `challenges/c131_scrypt_cost_scaling.py` | `[OK] c131_scrypt_cost_scaling: n4096=6.3ms, n16384=27.8ms (ratio=4.45x), deterministic=1/1` |
| `challenges/c132_hkdf_sha512_ceiling.py` | `[OK] c132_hkdf_sha512_ceiling: distinct_from_sha256=20/20, max_16320B_ok=1/1, over_16321B_rejected=1/1` |
| `challenges/c133_hmac_equivalent_keys.py` | `[OK] c133_hmac_equivalent_keys: equiv_collided=20/20, fixed32_ctrl=0/20` |
| `challenges/c134_pbkdf2_hmac_key_wrap_equiv.py` | `[OK] c134_pbkdf2_hmac_key_wrap_equiv: collided=20/20, distinct_pw_ctrl=0/20` |
| `challenges/c135_hmac_prefix_oracle_forgery.py` | `[OK] c135_hmac_prefix_oracle_forgery: forged=20/20, compare_digest_ctrl=0/20` |
| `challenges/c136_hkdf_salt_zero_vs_empty.py` | `[OK] c136_hkdf_salt_zero_vs_empty: equiv_collided=20/20, rand_salt_ctrl=0/20` |
| `challenges/c137_pbkdf2_iter1_pin_crack.py` | `[OK] c137_pbkdf2_iter1_pin_crack: cracked=20/20, high_entropy_ctrl=0/20` |
| `challenges/c138_oprf_missing_dleq_tagging.py` | `[OK] c138_oprf_missing_dleq_tagging: tagged_no_dleq=20/20, dleq_ctrl=0/20` |
| `challenges/c139_pedersen_trapdoor_equivocation.py` | `[OK] c139_pedersen_trapdoor_equivocation: equivocated=20/20, nums_ctrl=0/20` |
| `challenges/c140_rainbow_table_vs_salted_scrypt.py` | `[OK] c140_rainbow_table_vs_salted_scrypt: cracked_unsalted=20/20, salted_scrypt_ctrl=0/20` |
| `challenges/c141_hkdf_low_entropy_pin_misuse.py` | `[OK] c141_hkdf_low_entropy_pin_misuse: cracked_pin=20/20, high_ikm_ctrl=0/20` |
| `challenges/c142_hmac_long_key_equivalence.py` | `[OK] c142_hmac_long_key_equivalence: equiv_long=20/20, fixed_32b_ctrl=0/20` |
| `challenges/c143_wots_missing_checksum_forgery.py` | `[OK] c143_wots_missing_checksum_forgery: forged_no_csum=20/20, csum_ctrl=0/20` |
| `challenges/c144_hkdf_expand_info_ambiguity_confusion.py` | `[OK] c144_hkdf_expand_info_ambiguity_confusion: raw info concatenation collided keys across contexts, length-prefixed fix separates PASS` |
| `challenges/c145_siphash_key_recovery_short_rounds.py` | `[OK] c145_siphash_key_recovery_short_rounds: reduced_siphash_collisions=400/400, siphash24_ctrl=0/400 PASS` |
| `challenges/c146_cose_cbor_duplicate_map_key_bypass.py` | `[OK] c146_cose_cbor_duplicate_map_key_bypass: duplicate CBOR kid smuggled admin role across parser mismatch, strict RFC 8949 fix rejects PASS` |
| `challenges/c147_pedersen_commitment_discrete_log_trapdoor_break.py` | `[OK] c147_pedersen_commitment_discrete_log_trapdoor_break: known log_g(h) equivocated Pedersen commitment, NUMS hash-to-group fix blocks PASS` |
| `challenges/c148_rfc5869_hkdf_sha256_test_vector.py` | `[OK] c148_rfc5869_hkdf_sha256_test_vector: OpenSSL HKDF-SHA256 matched RFC 5869 A.1 byte-for-byte PASS` |
| `challenges/c149_rfc7914_scrypt_kdf_conformance.py` | `[OK] c149_rfc7914_scrypt_kdf_conformance: OpenSSL Scrypt matched RFC 7914 §12 vector 1 byte-for-byte PASS` |
| `challenges/c150_rfc4493_aes_cmac_conformance.py` | `[OK] c150_rfc4493_aes_cmac_conformance: OpenSSL AES-128-CMAC matched RFC 4493 Example 1 byte-for-byte PASS` |
| `challenges/c151_cose_cbor_duplicate_key.py` | `[OK] C151 COSE/CBOR (RFC 9052 C.2.1 binary vector + RFC 8949 duplicate-key rejection): PASS` |
| `challenges/c152_jwt_kid_traversal_key_confusion_guard.py` | `[OK] C152: OK` |
| `challenges/c153_frost_commitment_reuse_binding_guard.py` | `[OK] C153: OK` |
| `challenges/c154_kdf_memory_cost_downgrade_attack.py` | `[OK] C154: OK` |
| `challenges/c155_hmac_long_key_prehash_skip_attack.py` | `[OK] C155: OK` |
| `challenges/c156_slhdsa_wots_checksum_omission_attack.py` | `[OK] C156: OK` |
| `challenges/c157_jwt_jku_ssrf_jwk_injection_attack.py` | `[OK] C157: OK` |
| `challenges/c158_hkdf_extract_salt_omission_attack.py` | `[OK] C158: OK` |
| `challenges/c159_cbc_mac_iv_forgery.py` | `[OK] c159_cbc_mac_iv_forgery: cbcmac_forged=20/20, hmac_ctrl=0/20` |
| `challenges/c160_jwt_alg_none_bypass.py` | `[OK] c160_jwt_alg_none_bypass: bypassed=20/20, strict_allowlist_ctrl=0/20` |
| `challenges/c161_argon2_zero_salt_lane_collision.py` | `[OK] c161_argon2_zero_salt_lane_collision: static-salt table cracked 4/4 users, unique-salt scrypt fix cracked 0/4 PASS` |
| `challenges/c162_k8s_sa_jwt_audience_confusion_attack.py` | `[OK] C162: OK` |
| `challenges/c163_recursive_snark_limb_overflow.py` | `[OK] C163 Recursive SNARK Limbs: out-of-range 88-bit limb rejected PASS` |
| `challenges/c164_aes_ctr_nonce_reuse.py` | `[OK] C39 AES-CTR Nonce-Reuse: 50/50 recovered, unique_nonce_ctrl=0/50 (1.3 ms)` |
| `challenges/c165_aes_gcm_non96_iv.py` | `[OK] C54 AES-GCM Non-96-bit IV GHASH: j0_derived=PASS, strict_96bit_ctrl=0/3 (0.7 ms)` |
| `challenges/c166_chacha20_nonce_reuse.py` | `[OK] C58 ChaCha20 Nonce-Reuse: 50/50 recovered, unique_nonce_ctrl=0/50 (1.3 ms)` |
| `challenges/c167_siv_nonce_misuse_resistant.py` | `[OK] C66 Nonce-Misuse-Resistant SIV vs CTR: ctr_leaks=20/20, siv_ctrl=0/20 PASS (1.7 ms)` |
| `challenges/c168_chacha20_aad_tag_integrity.py` | `[OK] C92 ChaCha20-Poly1305 AAD/Tag Integrity: valid=50/50, aad_bypass=0/50, tag_bypass=0/50 PASS (1.2 ms)` |
| `challenges/c169_aes_gcm_tag_truncation.py` | `[OK] c169_aes_gcm_tag_truncation: 8bit_forged=1/1 (attempts=142), 128bit_forged=0/256, orig_tag_len=16B` |
| `challenges/c170_aead_key_commitment.py` | `[OK] c170_aead_key_commitment: valid=20/20, wrong_key_bypass=0/20` |
| `challenges/c171_aes_gcm_zero_iv_leak.py` | `[OK] c171_aes_gcm_zero_iv_leak: zero_iv_unique=1/20, random_iv_unique=20/20` |
| `challenges/c172_aes_gmac_aad_only.py` | `[OK] c172_aes_gmac_aad_only: valid=20/20, aad_tamper_bypass=0/20` |
| `challenges/c173_aes_key_wrap_rfc3394.py` | `[OK] c173_aes_key_wrap_rfc3394: valid=20/20 (40B), tamper_bypass=0/20` |
| `challenges/c174_poly1305_mac_standalone.py` | `[OK] c174_poly1305_mac_standalone: valid=20/20 (16B), msg_tamper_bypass=0/20, tag_tamper_bypass=0/20` |
| `challenges/c175_aes_key_wrap_with_padding.py` | `[OK] c175_aes_key_wrap_with_padding: valid=20/20, tamper_bypass=0/20` |
| `challenges/c176_aes_ccm_aead.py` | `[OK] c176_aes_ccm_aead: valid=20/20, aad_bypass=0/20, ct_bypass=0/20` |
| `challenges/c177_aes_gcmsiv_nonce_misuse.py` | `[OK] c177_aes_gcmsiv_nonce_misuse: distinct_cts=20/20, valid=20/20, tamper_bypass=0/20` |
| `challenges/c178_aes_ocb3_aead.py` | `[OK] c178_aes_ocb3_aead: valid=20/20, aad_bypass=0/20, ct_bypass=0/20` |
| `challenges/c179_aes_gcm_siv_vs_gcm_nonce_reuse.py` | `[OK] c179_aes_gcm_siv_vs_gcm_nonce_reuse: gcm_recovered=20/20, aesgcmsiv_ctrl=0/20` |
| `challenges/c180_chacha20_poly1305_poly_key_reuse.py` | `[OK] c180_chacha20_poly1305_poly_key_reuse: forged=20/20, unique_key_ctrl=0/20` |
| `challenges/c181_aes_ctr_counter_wrap_reuse.py` | `[OK] c181_aes_ctr_counter_wrap_reuse: wrapped_recovered=10/10, ctr128_ctrl=0/10` |
| `challenges/c182_aes_gcm_zero_ghash_key_forgery.py` | `[OK] c182_aes_gcm_zero_ghash_key_forgery: forged=20/20, aesgcm_ctrl=0/20` |
| `challenges/c183_mldsa_nonce_reuse_recovery.py` | `[OK] c183_mldsa_nonce_reuse_recovery: recovered=10/10, fresh_mask_ctrl=0/10` |
| `challenges/c184_aes_gcm_gf2_128_root_recovery.py` | `[OK] c184_aes_gcm_gf2_128_root_recovery: recovered=10/10, unique_nonce_ctrl=0/10` |
| `challenges/c185_aead_partitioning_oracle.py` | `[OK] c185_aead_partitioning_oracle: recovered_8q=10/10, committing_ctrl=0/10` |
| `challenges/c186_aead_stream_reorder_truncation.py` | `[OK] c186_aead_stream_reorder_truncation: reordered_naive=20/20, stream_aad_ctrl=0/20` |
| `challenges/c187_aead_counter_wrap_rekey.py` | `[OK] c187_aead_counter_wrap_rekey: leaked_wrapped=20/20, rekey_limit_ctrl=0/20` |
| `challenges/c188_aead_tag_truncation_amp.py` | `[OK] c188_aead_tag_truncation_amp: forged_12bit=5/5, full_128bit_ctrl=0/5` |
| `challenges/c189_aes_xts_sector_swap_malleability.py` | `[OK] c189_aes_xts_sector_swap_malleability: swapped_xts=20/20, aead_sector_ctrl=0/20` |
| `challenges/c190_bidirectional_aead_nonce_clash.py` | `[OK] c190_bidirectional_aead_nonce_clash: leaked_shared=20/20, directional_hkdf_ctrl=0/20` |
| `challenges/c191_aead_aad_omission_replay.py` | `[OK] c191_aead_aad_omission_replay: replayed_no_aad=20/20, aad_bound_ctrl=0/20` |
| `challenges/c192_aes_gcm_forged_tag_from_h.py` | `[OK] c192_aes_gcm_forged_tag_from_h: forged_reused=20/20, fresh_nonce_ctrl=0/20` |
| `challenges/c193_aead_multimsg_crib_drag.py` | `[OK] c193_aead_multimsg_crib_drag: recovered_reused=20/20, unique_nonce_ctrl=0/20` |
| `challenges/c194_aes_gcm_siv_polyval_key_reuse_forgery.py` | `[OK] c194_aes_gcm_siv_polyval_key_reuse_forgery: recovered H & S over GF(2^128), forged 2-block tag, per-nonce KDF fix PASS` |
| `challenges/c195_aes_ocb2_minimal_block_forgery.py` | `[OK] c195_aes_ocb2_minimal_block_forgery: Inoue-Minematsu 1-block OCB2 forgery verified (p=1.0), OCB3 domain-separated fix rejects PASS` |
| `challenges/c196_chacha20_poly1305_invisible_salamanders.py` | `[OK] c196_chacha20_poly1305_invisible_salamanders: crafted single ciphertext verifying under 2 distinct keys, CTX key-committing fix rejects PASS` |
| `challenges/c197_acorn_ascon_nonce_misuse_state_recovery.py` | `[OK] c197_acorn_ascon_nonce_misuse_state_recovery: duplex-sponge nonce reuse leaked full first block, SIV synthetic-nonce fix isolates PASS` |
| `challenges/c198_aes_gcm_short_tag_truncation_forgery.py` | `[OK] c198_aes_gcm_short_tag_truncation_forgery: 12-bit truncated tag forged in 846 attempts, 128-bit full tag 0/4096 PASS` |
| `challenges/c199_aes_xts_sector_tweak_reuse_malleability.py` | `[OK] c199_aes_xts_sector_tweak_reuse_malleability: XTS snapshot splice forged ADMIN+9000 sector, per-sector AEAD tag fix rejects PASS` |
| `challenges/c200_chacha20_poly1305_r_clamp_verification.py` | `[OK] c200_chacha20_poly1305_r_clamp_verification: unclamped=5/5, clamped_ctrl=0/5 PASS` |
| `challenges/c201_macsec_pn_exhaustion_sak_rotation.py` | `[OK] c201_macsec_pn_exhaustion_sak_rotation: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c202_zk_recursive_snark_frozen_heart_fiat_shamir.py` | `[OK] c202_zk_recursive_snark_frozen_heart_fiat_shamir: proof replayed across forged pub_in when omitted from transcript; full VK||pub_in||R Fiat-Shamir rejects PASS` |
| `challenges/c203_wycheproof_aes_gcm_edge_cases.py` | `[OK] c203_wycheproof_aes_gcm_edge_cases: OpenSSL AES-256-GCM passed empty-PT, tag-flip, AAD-mismatch & 0-IV checks PASS` |
| `challenges/c204_wycheproof_chacha20_poly1305_rfc8439.py` | `[OK] c204_wycheproof_chacha20_poly1305_rfc8439: OpenSSL matched RFC 8439 2.8.2 tag & rejected tampered tag PASS` |
| `challenges/c205_wycheproof_aes_ccm_conformance.py` | `[OK] c205_wycheproof_aes_ccm_conformance: OpenSSL AES-128-CCM verified & rejected AAD mismatch PASS` |
| `challenges/c206_wycheproof_aes_ocb3_conformance.py` | `[OK] c206_wycheproof_aes_ocb3_conformance: OpenSSL AES-128-OCB3 verified & rejected tag flip PASS` |
| `challenges/c207_wycheproof_aes_gcmsiv_conformance.py` | `[OK] c207_wycheproof_aes_gcmsiv_conformance: OpenSSL AES-256-GCM-SIV verified & rejected tag flip PASS` |
| `challenges/c208_rfc3394_aes_keywrap_conformance.py` | `[OK] c208_rfc3394_aes_keywrap_conformance: OpenSSL AES-128 Key Wrap matched RFC 3394 §4.1 byte-for-byte PASS` |
| `challenges/c209_hpke_nonce_reuse_export.py` | `[OK] C209 HPKE (RFC 9180 A.1.1 5/5 AEAD vectors + sequence wraparound guard): PASS` |
| `challenges/c210_aead_invisible_salamanders_key_commit_attack.py` | `[OK] C210: OK` |
| `challenges/c211_aes_gcm_siv_nonce_misuse_ghash_attack.py` | `[OK] C211: OK` |
| `challenges/c212_aes_xts_sector_tweak_reuse_attack.py` | `[OK] C212: OK` |
| `challenges/c213_poly1305_s_carry_wrap_attack.py` | `[OK] C213: OK` |
| `challenges/c214_ascon_sponge_nonce_misuse_state_attack.py` | `[OK] C214: OK` |
| `challenges/c215_aes_gcm_nonce_reuse.py` | `[OK] C17 AES-GCM Nonce-Reuse: recovered GHASH H & forged valid tag, unique_nonce_ctrl=0/10 (6.1 ms)` |
| `challenges/c216_chacha20_poly1305_nonce_reuse.py` | `[OK] C45 ChaCha20-Poly1305 Nonce-Reuse: recovered (r, s) & forged valid tag PASS, unique_nonce_ctrl=0/10 (0.7 ms)` |
| `challenges/c217_aes_gcm_multiblock_aad.py` | `[OK] C79 AES-GCM Multi-Block + AAD Forgery: forged_48B_aad=PASS, unique_nonce_ctrl=0/10 (0.8 ms)` |
| `challenges/c218_aes_gcm_short_nonce_collision.py` | `[OK] c218_aes_gcm_short_nonce_collision: collided=10/10 (20-bit), nonce96_ctrl=0/10` |
| `challenges/c219_aead_invisible_salamander_commitment.py` | `[OK] c219_aead_invisible_salamander_commitment: collided=20/20, committing_ctrl=0/20` |
| `challenges/c220_sponge_mac_state_continuation.py` | `[OK] c220_sponge_mac_state_continuation: forged=20/20, blake2b_keyed_ctrl=0/20` |
| `challenges/c221_aes_cbcr_arbitrary_forgery.py` | `[OK] c221_aes_cbcr_arbitrary_forgery: forged=5/5, aesgcm_ctrl=0/5` |
| `challenges/c222_aes128_2r_structural_diff.py` | `[OK] c222_aes128_2r_structural_diff: distinguished_2r=5/5, aes128_10r_ctrl=0/5` |
| `challenges/c223_frost_nonce_reuse.py` | `[OK] C702 FROST (RFC 9591 KAT + Schnorr verify): 5/5 shares recovered, fresh-nonce control=0/5 PASS` |
| `challenges/c224_rsa_bleichenbacher_million_msg_interval_shrink.py` | `[OK] c224_rsa_bleichenbacher_million_msg_interval_shrink: Bleichenbacher Million-Message Interval Shrinkage verified PASS` |
| `challenges/c225_accumulators_rsa_missing_coprime_poe.py` | `[OK] c225_accumulators_rsa_missing_coprime_poe: RSA Cryptographic Accumulator Missing Proof-of-Exponentiation Check verified PASS` |
| `challenges/c226_pkcs11_cka_extractable_policy_guard.py` | `[OK] C226 PKCS#11 HSM CKA_EXTRACTABLE Policy Guard: verified PASS` |
| `challenges/c227_rsa_pkcs1_padding_oracle.py` | `[OK] C227: OK` |
| `challenges/c228_rsa_sliding_window_flush_reload.py` | `[OK] C228: OK` |
| `challenges/c229_utf8_overlong_encoding_traversal.py` | `[OK] C229: OK` |
| `challenges/c230_roca_weak_prime_fingerprint.py` | `[OK] C230: OK` |
| `challenges/c231_rsa_partial_key_exposure.py` | `[OK] C231: OK` |
| `challenges/c232_manger_oaep_b_oracle.py` | `[OK] C232: OK` |
| `challenges/c233_rsa_small_crt_dp_exponent.py` | `[OK] C233: OK` |
| `challenges/c234_c2a_verify.py` | `[OK] C234: RSA-896 (896 bits, verify published factorisation): PASS (24.34 ms)` |
| `challenges/c234_c2a_verify.py` | `[OK] C2A: RSA-250 (829 bits, verify published factorisation): PASS (26.45 ms)` |
| `challenges/c235_factoring_ladder.py` | `[OK] C2B 35-bit (11 digits): 17183539171 -> 131101 x 131071 (0.22 ms)` |
| `challenges/c235_factoring_ladder.py` | `[OK] C2B 48-bit (15 digits): 281475647799167 -> 16777259 x 16777213 (0.33 ms)` |
| `challenges/c235_factoring_ladder.py` | `[OK] C2B 60-bit (19 digits): 1152921470247108503 -> 1073741827 x 1073741789 (5.52 ms)` |
| `challenges/c235_factoring_ladder.py` | `[OK] C235 128-bit control (bounded budget=2000): factored=0/1 PASS` |
| `challenges/c236_batch_gcd.py` | `[OK] C3 Batch GCD (N=64, K=4, 256-bit): found=4/4 planted (gcd=0.8 ms, gen=0.0 ms)` |
| `challenges/c236_batch_gcd.py` | `[OK] C3 Batch GCD unplanted control (N=16, K=0, 64-bit): false_positives=0/16 PASS` |
| `challenges/c237_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.20): 20/20 recovered (2.4 ms)` |
| `challenges/c237_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.25): 9/20 recovered (15.3 ms)` |
| `challenges/c237_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.28): 0/20 recovered (46.5 ms)` |
| `challenges/c237_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.30): 0/20 recovered (19.8 ms)` |
| `challenges/c237_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.33): 0/20 recovered (20.4 ms)` |
| `challenges/c237_wiener_sweep.py` | `[OK] C4 Wiener (1024-bit, delta=0.40): 0/20 recovered (40.0 ms)` |
| `challenges/c238_rsa_pss_vs_pkcs1v15.py` | `[OK] C57 RSA-PSS vs PKCS#1 v1.5: pkcs1v15_unique=1/20, rsa_pss_unique=20/20 PASS (10.8 ms)` |
| `challenges/c239_wiener_vs_bd_boundary.py` | `[OK] C68 Wiener vs Boneh-Durfee Boundary: wiener(0.20)=10/10, wiener(0.27)=0/10 [C26=3/3], full_d(0.45)=0/10 PASS (175.6 ms)` |
| `challenges/c240_pollard_rho_dlog.py` | `[OK] C69 Pollard Rho DLog (q=100003): 10/10 recovered, 256-bit_ctrl=0/3 (10.3 ms)` |
| `challenges/c241_rsa_cross_mode_confusion.py` | `[OK] C82 RSA Cross-Mode Padding Confusion: shared_key_forged=1/1 PASS, key_sep_ctrl=0/1 (7.6 ms)` |
| `challenges/c242_rsa_e3_low_msg.py` | `[OK] C90 RSA e=3 Low-Message Cube-Root: 20/20 recovered, oaep_ctrl=0/20 (14.2 ms)` |
| `challenges/c243_rsa_pss_salt_length.py` | `[OK] c243_rsa_pss_salt_length: salt0_unique=1/20, max_salt_unique=20/20` |
| `challenges/c244_rsa_oaep_label_binding.py` | `[OK] c244_rsa_oaep_label_binding: valid=20/20, wrong_label_bypass=0/40` |
| `challenges/c245_rsa_oaep_ind_cpa.py` | `[OK] c245_rsa_oaep_ind_cpa: unique_cts=20/20, tamper_bypass=0/20` |
| `challenges/c246_dixon_random_squares.py` | `[OK] c246_dixon_random_squares: factored=10/10 (28-bit), prime_ctrl=0/10` |
| `challenges/c247_rsa_common_prime_multi_target.py` | `[OK] c247_rsa_common_prime_multi_target: vuln_factored=10/10, indep_ctrl=0/15` |
| `challenges/c248_rsa_degenerate_e1.py` | `[OK] c248_rsa_degenerate_e1: e1_forged=20/20, rsa_pss_ctrl=0/20` |
| `challenges/c249_rsa_multi_prime_shared_factor.py` | `[OK] c249_rsa_multi_prime_shared_factor: shared_factored=10/10, indep_ctrl=0/10` |
| `challenges/c250_rsa_reused_prime_different_e.py` | `[OK] c250_rsa_reused_prime_different_e: recovered=20/20, indep_ctrl=0/20` |
| `challenges/c251_roca_primorial_factoring.py` | `[OK] c251_roca_primorial_factoring: roca_factored=5/5, random_rsa_ctrl=0/5` |
| `challenges/c252_noisy_robot_bleichenbacher_oracle.py` | `[OK] c252_noisy_robot_bleichenbacher_oracle: recovered=5/5, oaep_implicit_ctrl=0/5` |
| `challenges/c253_rsa_small_crt_dp_gcd.py` | `[OK] c253_rsa_small_crt_dp_gcd: factored=5/5, full_dp_ctrl=0/5` |
| `challenges/c254_rsa_partial_key_msb_d.py` | `[OK] c254_rsa_partial_key_msb_d: recovered_k=10/10, no_leak_ctrl=0/10` |
| `challenges/c255_blind_rsa_factor_reuse_link.py` | `[OK] c255_blind_rsa_factor_reuse_link: linked_reused=20/20, fresh_r_ctrl=0/20` |
| `challenges/c256_drown_cross_protocol_rsa.py` | `[OK] c256_drown_cross_protocol_rsa: decrypted_shared=5/5, ecdhe_sep_ctrl=0/5` |
| `challenges/c257_noisy_manger_oaep_oracle.py` | `[OK] c257_noisy_manger_oaep_oracle: recovered=5/5, ct_oaep_ctrl=0/5` |
| `challenges/c258_pss_zero_constant_refresh.py` | `[OK] c258_pss_zero_constant_refresh: corrupted=20/20, vss_c0_ctrl=0/20` |
| `challenges/c259_rsa_sign_decrypt_key_reuse.py` | `[OK] c259_rsa_sign_decrypt_key_reuse: decrypted_reused=20/20, key_sep_ctrl=0/20` |
| `challenges/c260_iot_batch_gcd_shared_prime.py` | `[OK] c260_iot_batch_gcd_shared_prime: cracked_iot=5/5, csprng_ctrl=0/5` |
| `challenges/c261_bleichenbacher_si_narrowing.py` | `[OK] c261_bleichenbacher_si_narrowing: narrowed=5/5, implicit_rej_ctrl=0/5` |
| `challenges/c262_rsa_d_to_pq_miller_rabin.py` | `[OK] c262_rsa_d_to_pq_miller_rabin: factored_with_d=10/10, public_only_ctrl=0/10` |
| `challenges/c263_rsa_oaep_label_confusion.py` | `[OK] c263_rsa_oaep_label_confusion: confused=20/20, lhash_check_ctrl=0/20` |
| `challenges/c264_rsa_imbalanced_prime_rho.py` | `[OK] c264_rsa_imbalanced_prime_rho: factored_imbalanced=10/10, balanced_ctrl=0/10` |
| `challenges/c265_rsa_pkcs1_short_ps_check.py` | `[OK] c265_rsa_pkcs1_short_ps_check: accepted_lenient=20/20, strict_ps8_ctrl=0/20` |
| `challenges/c266_rsa_common_modulus_bezout.py` | `[OK] c266_rsa_common_modulus_bezout: recovered_shared=20/20, distinct_n_ctrl=0/20` |
| `challenges/c267_blind_rsa_unblinded_factor_oracle_forgery.py` | `[OK] c267_blind_rsa_unblinded_factor_oracle_forgery: multiplicative blind RSA forged S(m1*m2), RFC 9474 randomized PSS fix blocks PASS` |
| `challenges/c268_rsa_wiener_large_e_continued_fractions.py` | `[OK] c268_rsa_wiener_large_e_continued_fractions: small-d 1024-bit RSA factored via continued fractions, e=65537 control safe PASS` |
| `challenges/c269_pollard_kangaroo_bounded_dlog.py` | `[OK] c269_pollard_kangaroo_bounded_dlog: Pollard Kangaroo recovered bounded x=1047952 in O(sqrt(65536)), full-range control safe PASS` |
| `challenges/c270_williams_p_plus_1_lucas_factoring.py` | `[OK] c270_williams_p_plus_1_lucas_factoring: Williams p+1 Lucas chain factored N (smooth p+1) recovering p=2807846861819 PASS` |
| `challenges/c271_rsa_rabin_chosen_ciphertext_root_factoring.py` | `[OK] c271_rsa_rabin_chosen_ciphertext_root_factoring: Rabin CCA oracle factored 128-bit N in 2 queries PASS` |
| `challenges/c272_rsa_bleichenbacher_06_cube_root_forge.py` | `[OK] c272_rsa_bleichenbacher_06_cube_root_forge: forged 2048-bit e=3 RSA signature via integer cube root (0 key knowledge), strict PKCS#1 fix rejects PASS` |
| `challenges/c273_rsa_parity_lsb_binary_search_decrypt.py` | `[OK] c273_rsa_parity_lsb_binary_search_decrypt: 1-bit parity oracle decrypted 256-bit RSA ciphertext in 260 queries PASS` |
| `challenges/c274_tls_drown_sslv2_bleichenbacher_cross_protocol.py` | `[OK] c274_tls_drown_sslv2_bleichenbacher_cross_protocol: shared RSA key decrypted TLS PMS via SSLv2 oracle, key-isolation fix blocks PASS` |
| `challenges/c275_tls_freak_export_rsa_512_factoring.py` | `[OK] c275_tls_freak_export_rsa_512_factoring: Pollard-rho factored export RSA key and decrypted TLS PMS, >=2048-bit policy rejects PASS` |
| `challenges/c276_hsm_pkcs11_cka_extractable_wrap_leak.py` | `[OK] c276_hsm_pkcs11_cka_extractable_wrap_leak: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c277_pkcs11_hsm_wrap_key_attribute_oracle.py` | `[OK] c277_pkcs11_hsm_wrap_key_attribute_oracle: extracted CKA_SENSITIVE master key via untrusted C_WrapKey; CKA_WRAP_WITH_TRUSTED=True blocks PASS` |
| `challenges/c278_rsa_crt_qinv_sign_leak_attack.py` | `[OK] C278: OK` |
| `challenges/c279_pkcs1_digestinfo_null_injection_attack.py` | `[OK] C279: OK` |
| `challenges/c280_rsa_multiprime_unbalanced_factor_attack.py` | `[OK] C280: OK` |
| `challenges/c281_rsa_pss_zero_salt_deterministic_attack.py` | `[OK] C281: OK` |
| `challenges/c282_iot_batch_gcd_shared_prime_attack.py` | `[OK] C282: OK` |
| `challenges/c283_rsa_shared_prime_weak_rng_attack.py` | `[OK] C283: OK` |
| `challenges/c284_rsa_e3_cube_root_unpadded_attack.py` | `[OK] C284: OK` |
| `challenges/c285_common_modulus.py` | `[OK] C14 RSA Common Modulus (2048-bit, e1=65537, e2=17): 200/200 recovered, diffmod_ctrl=0/200 (194.0 ms)` |
| `challenges/c286_fermat_close_primes.py` | `[OK] C19 Fermat Close-Prime (2048-bit): 3/3 factored, random_ctrl=0/3 (816.6 ms)` |
| `challenges/c287_e3_sig_forgery.py` | `[OK] C23 e=3 Sig Forgery (2048-bit): lax=20/20, strict_ctrl=0/20 (329.0 ms)` |
| `challenges/c288_weak_prng_rsa.py` | `[OK] C41 Weak-PRNG RSA Shared-Prime: 10/10 factored, urandom_ctrl=0/10 (151.1 ms)` |
| `challenges/c289_textbook_rsa_homomorphism.py` | `[OK] C55 Textbook RSA Homomorphism: 20/20 forged, rsa_pss_ctrl=0/1 PASS (121.5 ms)` |
| `challenges/c290_manger_oracle.py` | `[OK] C62 RSA-OAEP Manger >=B Oracle (512-bit): 5/5 recovered, uniform_err_ctrl=0/5 (1553.0 ms)` |
| `challenges/c291_rsa_leaked_dp.py` | `[OK] C72 RSA-CRT Leaked d_p Factoring (1024-bit): 10/10 factored, random_dp_ctrl=0/10 (119.0 ms)` |
| `challenges/c292_pollard_p_minus_1.py` | `[OK] C73 Pollard p-1 Smooth-Prime (512-bit): 5/5 factored, random_prime_ctrl=0/5 (59.4 ms)` |
| `challenges/c293_williams_p_plus_1.py` | `[OK] C74 Williams p+1 Lucas Factoring (512-bit): 3/3 factored, random_prime_ctrl=0/3 (246.8 ms)` |
| `challenges/c294_lenstra_ecm.py` | `[OK] C75 Lenstra ECM (20-bit factor in 120-bit N): 5/5 factored, prime_ctrl=0/5 (110.1 ms)` |
| `challenges/c295_rsa_blind_sig_forgery.py` | `[OK] c295_rsa_blind_sig_forgery: textbook_forged=20/20, rsa_pss_ctrl=0/20` |
| `challenges/c296_rsa_leaked_d_factoring.py` | `[OK] c296_rsa_leaked_d_factoring: factored=20/20 (1024-bit), wrong_d_ctrl=0/20` |
| `challenges/c297_rabin_cca_factoring.py` | `[OK] c297_rabin_cca_factoring: factored=20/20 (1024-bit), padded_oracle_ctrl=0/20` |
| `challenges/c298_rsa_leaked_phi_factoring.py` | `[OK] c298_rsa_leaked_phi_factoring: factored=20/20 (2048-bit), wrong_phi_ctrl=0/20` |
| `challenges/c299_pollard_pm1_factoring.py` | `[OK] c299_pollard_pm1_factoring: factored=10/10, safe_prime_ctrl=0/10` |
| `challenges/c300_pollard_rho_dlog.py` | `[OK] c300_pollard_rho_dlog: recovered=10/10 (22-bit q), large_order_ctrl=0/10` |
| `challenges/c301_rsa_small_m_cuberoot.py` | `[OK] c301_rsa_small_m_cuberoot: recovered=20/20, oaep_ctrl=0/20` |
| `challenges/c302_rsa_crt_dp_dq_mismatch.py` | `[OK] c302_rsa_crt_dp_dq_mismatch: factored=20/20 (1024-bit), guarded_ctrl=0/20` |
| `challenges/c303_rsa_small_crt_dp.py` | `[OK] c303_rsa_small_crt_dp: factored=10/10, full_dp_ctrl=0/10` |
| `challenges/c304_rsa_pkcs1v15_bleichenbacher_06_cube.py` | `[OK] c304_rsa_pkcs1v15_bleichenbacher_06_cube: naive_forged=20/20, strict_der_ctrl=0/20` |
| `challenges/c305_rsa_malleable_unpadded_multiply.py` | `[OK] c305_rsa_malleable_unpadded_multiply: recovered=20/20, oaep_ctrl=0/20` |
| `challenges/c306_rsa_fermat_imbalanced_shift.py` | `[OK] c306_rsa_fermat_imbalanced_shift: factored=10/10 (k=3), random_ratio_ctrl=0/10` |
| `challenges/c307_rsa_wiener_small_d_512.py` | `[OK] c307_rsa_wiener_small_d_512: recovered=20/20, std_e65537_ctrl=0/20` |
| `challenges/c308_rsa_e3_bleichenbacher_suffix.py` | `[OK] c308_rsa_e3_bleichenbacher_suffix: forged_sloppy=10/10, strict_parser_ctrl=0/10` |
| `challenges/c309_rsa_oaep_mgf1_truncation_attack.py` | `[OK] C309: OK` |
| `challenges/c310_bleichenbacher.py` | `[OK] C10 Bleichenbacher (256-bit): 1/1 recovered, implicit_reject_ctrl=0/1 | queries median=6299, max=6299 (719.2 ms)` |
| `challenges/c311_rsa_lsb_oracle.py` | `[OK] C34 RSA LSB Parity Oracle (1024-bit): 2/2 recovered, oaep_ctrl=0/2 (5974.0 ms)` |
| `challenges/c312_boneh_durfee_lattice_bound.py` | `[OK] C312: OK` |
| `challenges/c313_franklin_reiter_linear_pad.py` | `[OK] C313: OK` |
| `challenges/c314_pqc_acvp.py` | `[OK] C13 Lean 4 (LatticeCryptoDefs.lean): verified (248.6 ms)` |
| `challenges/c314_pqc_acvp.py` | `[OK] C13 ML-KEM (FIPS 203 keyGen ACVP, src=tests/fixtures/acvp): 3/3 computed-and-matched (6.4 ms)` |
| `challenges/c314_pqc_acvp.py` | `[OK] C13 ML-DSA (FIPS 204 keyGen ACVP, src=tests/fixtures/acvp): 3/3 computed-and-matched (18.4 ms)` |
| `challenges/c314_pqc_acvp.py` | `[OK] C13 SLH-DSA (FIPS 205 SHA2-128f): keyGen+sign+verify PASS, tampered_ctrl=rejected (178.5 ms)` |
| `challenges/c315_merkle_hellman_knapsack_lll_recovery.py` | `[OK] c315_merkle_hellman_knapsack_lll_recovery: low-density (d=0.855 < 0.941) knapsack inverted exact 16-bit plaintext PASS` |
| `challenges/c316_rsa_boneh_glenn_partial_key_exposure_lsb.py` | `[OK] c316_rsa_boneh_glenn_partial_key_exposure_lsb: known LSBs of d factored 128-bit RSA modulus via BDF relation PASS` |
| `challenges/c317_rsa_coppersmith_franklin_reiter_affine_gcd.py` | `[OK] c317_rsa_coppersmith_franklin_reiter_affine_gcd: polynomial GCD over Z_N[x] recovered exact m1 without factoring N PASS` |
| `challenges/c318_dilithium_acvp_keygen_conformance.py` | `[OK] C710 ML-DSA ACVP+Sign/Verify: 3/3 ACVP vectors + 5/5 sign/verify PASS` |
| `challenges/c319_franklin_reiter.py` | `[OK] C20 Franklin-Reiter (2048-bit, e=3): 50/50 recovered, unrelated_ctrl=0/50 (52.0 ms)` |
| `challenges/c320_babai_cvp.py` | `[SKIP] C320 Babai Nearest Plane CVP: skipped (fpylll not installed)` |
| `challenges/c321_lwe_babai_cvp.py` | `[SKIP] C321 LWE-to-CVP Babai: skipped (fpylll not installed)` |
| `challenges/c322_hastad_e5.py` | `[OK] C37 Hastad Broadcast (e=5, 1024-bit): 20/20 recovered, oaep_ctrl=0/20 (675.7 ms)` |
| `challenges/c323_hastad_linear_scale.py` | `[OK] C78 Hastad Scaled-Message (e=3, 1024-bit): 20/20 recovered, oaep_ctrl=0/20 (190.1 ms)` |
| `challenges/c324_knapsack_lll_break.py` | `[SKIP] C324 Merkle-Hellman Knapsack LLL: skipped (fpylll not installed)` |
| `challenges/c325_rsa_small_e_coppersmith_pad.py` | `[OK] c325_rsa_small_e_coppersmith_pad: recovered=20/20, oaep_ctrl=0/20` |
| `challenges/c326_rsa_roca_coppersmith_primorial_fingerprint.py` | `[OK] c326_rsa_roca_coppersmith_primorial_fingerprint: roca=5/5, uniform_ctrl=0/5 PASS` |
| `challenges/c327_hastad_broadcast.py` | `[OK] C8 Hastad (e=3, 2048-bit): unpadded=200/200, oaep_ctrl=0/200 (4778.3 ms)` |
| `challenges/c328_coppersmith_stereotyped.sage` | `[OK] C328 Coppersmith Stereotyped (1024-bit, e=3): 64-bit=5/5 recovered, 512-bit_ctrl=0/5 (5784.7 ms)` |
| `challenges/c329_hnp_fpylll_grid.py` | `[SKIP] C329 HNP Grid: skipped (fpylll not installed)` |
| `challenges/c330_coppersmith.sage` | `[OK] C330 Coppersmith (1024-bit, known=45% of p): 0/10 factored (9521.5 ms)` |
| `challenges/c330_coppersmith.sage` | `[OK] C330 Coppersmith (1024-bit, known=50% of p): 0/10 factored (5785.2 ms)` |
| `challenges/c330_coppersmith.sage` | `[OK] C330 Coppersmith (1024-bit, known=55% of p): 8/10 factored (28144.6 ms)` |
| `challenges/c330_coppersmith.sage` | `[OK] C330 Coppersmith (1024-bit, known=60% of p): 8/10 factored (28361.9 ms)` |
| `challenges/c331_lwe_bkz_ladder.py` | `[SKIP] C331 LWE BKZ Ladder: skipped (fpylll not installed)` |
| `challenges/c332_boneh_durfee.sage` | `[OK] C332 Boneh-Durfee (512-bit, delta=0.26, seed=2026): 3/3 recovered (bounds_contain=3/3), full_d_ctrl=0/3 PASS (24895.6 ms)` |
| `challenges/c333_ecdsa_sighash_single_bug_bitcoin_zero_hash.py` | `[OK] c333_ecdsa_sighash_single_bug_bitcoin_zero_hash: verified SIGHASH_SINGLE hash=1 bug and bounds-check fix PASS` |
| `challenges/c334_ecdsa_secp256k1_endomorphism_glv_check.py` | `[OK] c334_ecdsa_secp256k1_endomorphism_glv_check: verified attack/invariant and mitigation PASS` |
| `challenges/c335_ed25519_zip215_cofactor_ambiguity_split.py` | `[OK] c335_ed25519_zip215_cofactor_ambiguity_split: verified attack/invariant and mitigation PASS` |
| `challenges/c336_ed448_goldilocks_cofactor_4_validation.py` | `[OK] c336_ed448_goldilocks_cofactor_4_validation: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection verified PASS` |
| `challenges/c337_secp256r1_invalid_point_infinity_bypass.py` | `[OK] c337_secp256r1_invalid_point_infinity_bypass: NIST P-256 Point-at-Infinity Public Key Verification Bypass verified PASS` |
| `challenges/c338_circom_eddsa_babyjubjub_cofactor_8.py` | `[OK] c338_circom_eddsa_babyjubjub_cofactor_8: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA verified PASS` |
| `challenges/c339_blind_ecdsa_ros_concurrent_sessions.py` | `[OK] c339_blind_ecdsa_ros_concurrent_sessions: Blind Schnorr / Okamoto-Schnorr ROS Attack (Concurrent Sessions) verified PASS` |
| `challenges/c340_signal_pqxdh_pqopk_guard.py` | `[OK] C340 Signal PQXDH One-Time PQOPK Guard: verified PASS` |
| `challenges/c341_mpc_ecdsa_presignature_single_use_guard.py` | `[OK] C341 Threshold ECDSA Presignature Single-Use Guard: verified PASS` |
| `challenges/c342_xwing_mlkem_x25519_combiner_guard.py` | `[OK] C342 X-Wing ML-KEM+X25519 Combiner Guard: verified PASS` |
| `challenges/c343_pqxdh_opk_exhaustion_downgrade.py` | `[OK] C343: OK` |
| `challenges/c344_weierstrass_quadratic_twist_dlog.py` | `[OK] C344: OK` |
| `challenges/c345_ecdsa_lcg_nonce_prediction.py` | `[OK] C345: OK` |
| `challenges/c346_ecdsa_malleability.py` | `[OK] C36 ECDSA Malleability (P-256): 20/20 malleated-valid, low_s_ctrl=0/20 (6.1 ms)` |
| `challenges/c347_x25519_small_order.py` | `[OK] C48 X25519 Small-Order Torsion: 3/3 low-order points rejected (RFC 7748), valid_dh=PASS (16.4 ms)` |
| `challenges/c348_dh_mitm_vs_signed_ecdhe.py` | `[OK] C51 DH MitM vs Signed ECDHE: unauth_mitm=1/1 PASS, signed_ecdhe_ctrl=0/1 (4.2 ms)` |
| `challenges/c349_ed25519_context_sep.py` | `[OK] C60 Ed25519 Deterministic + Context-Sep: det_match=1/1 PASS, cross_ctx_ctrl=0/1 (1.9 ms)` |
| `challenges/c350_x25519_clamping.py` | `[OK] C63 X25519 RFC 7748 Clamping: 200/200 cofactor-8 & 255-bit PASS, unclamped_violations=194/200 (0.3 ms)` |
| `challenges/c351_forward_secrecy_ecdhe.py` | `[OK] C91 Static DH vs Ephemeral ECDHE Forward Secrecy: static_exposed=10/10, ecdhe_ctrl=0/10 PASS (13.2 ms)` |
| `challenges/c352_ed25519_batch_verify.py` | `[OK] C93 Ed25519 Batch Verification: valid_batch=PASS, single_corrupt_caught=20/20 (30.9 ms)` |
| `challenges/c353_dh_generator_validation.py` | `[OK] c353_dh_generator_validation: collapse=1/1 (s1=1, spm1_in_order2=True), bad_rejected=4/4, good_accepted=1/1` |
| `challenges/c354_ecdsa_rfc6979_determinism.py` | `[OK] c354_ecdsa_rfc6979_determinism: repeat_match=20/20, distinct_msgs_unique_k=20/20` |
| `challenges/c355_ed25519_canonical_s_check.py` | `[OK] c355_ed25519_canonical_s_check: valid=20/20, malleated_s_plus_L_accepted=0/20` |
| `challenges/c356_p256_offcurve_point_rejection.py` | `[OK] c356_p256_offcurve_point_rejection: valid=20/20, offcurve_rejected=20/20` |
| `challenges/c357_x448_key_agreement.py` | `[OK] c357_x448_key_agreement: matched=20/20 (56B), wrong_peer_match=0/20` |
| `challenges/c358_ed448_sign_verify.py` | `[OK] c358_ed448_sign_verify: valid=20/20 (114B), msg_tamper_bypass=0/20, sig_tamper_bypass=0/20` |
| `challenges/c359_ecdsa_secp256k1_low_s.py` | `[OK] c359_ecdsa_secp256k1_low_s: valid=20/20, tamper_bypass=0/20, low_s_valid=20/20` |
| `challenges/c360_x509_ed25519_cert_verify.py` | `[OK] c360_x509_ed25519_cert_verify: valid=10/10, tbs_tamper_bypass=0/10` |
| `challenges/c361_ecdsa_zero_sig_bypass.py` | `[OK] c361_ecdsa_zero_sig_bypass: buggy_forged=20/20, strict_range_ctrl=0/20` |
| `challenges/c362_ecdh_twist_security_leak.py` | `[OK] c362_ecdh_twist_security_leak: recovered=10/10 (r_t=16), on_curve_ctrl=0/10` |
| `challenges/c363_ed25519_small_order_pubkey_bypass.py` | `[OK] c363_ed25519_small_order_pubkey_bypass: naive_forged=20/20, strict_ctrl=0/20` |
| `challenges/c364_ecdsa_hash_truncation_confusion.py` | `[OK] c364_ecdsa_hash_truncation_confusion: forged=20/20, sha256_ctrl=0/20` |
| `challenges/c365_ecdsa_low_r_grinding_distinguisher.py` | `[OK] c365_ecdsa_low_r_grinding_distinguisher: distinguished=20/20, uniform_ctrl=0/20` |
| `challenges/c366_smart_anomalous_ecdlp.py` | `[OK] c366_smart_anomalous_ecdlp: recovered=5/5, non_anomalous_ctrl=0/5` |
| `challenges/c367_mov_supersingular_ecdlp.py` | `[OK] c367_mov_supersingular_ecdlp: recovered=5/5, high_embed_ctrl=0/5` |
| `challenges/c368_dh_subgroup_pohlig_crt.py` | `[OK] c368_dh_subgroup_pohlig_crt: recovered=5/5, safe_prime_ctrl=0/5` |
| `challenges/c369_curveball_cve_2020_0601.py` | `[OK] c369_curveball_cve_2020_0601: spoofed_custom_g=20/20, canon_g_ctrl=0/20` |
| `challenges/c370_ecvrf_cofactor_uniqueness.py` | `[OK] c370_ecvrf_cofactor_uniqueness: grinded=20/20, rfc9381_ctrl=0/20` |
| `challenges/c371_sidh_torsion_aux.py` | `[OK] c299_sidh_torsion_aux_attack: recovered=10/10, no_aux_torsion_ctrl=0/10` |
| `challenges/c372_jwe_invalid_curve_cve_2017_11424.py` | `[OK] c372_jwe_invalid_curve_cve_2017_11424: recovered=5/5, on_curve_ctrl=0/5` |
| `challenges/c373_dh_logjam_precomputation.py` | `[OK] c373_dh_logjam_precomputation: broken_weak=10/10, strong_256bit_ctrl=0/10` |
| `challenges/c374_ecdh_twist_confinement.py` | `[OK] c374_ecdh_twist_confinement: recovered=5/5, twist_secure_25519_ctrl=0/5` |
| `challenges/c375_ed25519_unclamped_identity_key.py` | `[OK] c375_ed25519_unclamped_identity_key: forged_id_pk=20/20, small_order_reject_ctrl=0/20` |
| `challenges/c376_ecdsa_public_only_nonce.py` | `[OK] c376_ecdsa_public_only_nonce: recovered_public_k=20/20, rfc6979_ctrl=0/20` |
| `challenges/c377_vm_fork_prng_ecdsa_reuse.py` | `[OK] c377_vm_fork_prng_ecdsa_reuse: recovered_cloned=20/20, reseeded_ctrl=0/20` |
| `challenges/c378_ed25519_noncanonical_r_encoding.py` | `[OK] c378_ed25519_noncanonical_r_encoding: malleated_lenient=20/20, canonical_ctrl=0/20` |
| `challenges/c379_schnorr_identity_point_bypass.py` | `[OK] c379_schnorr_identity_point_bypass: bypassed=20/20, strict_id_ctrl=0/20` |
| `challenges/c380_vrf_ecvrf_nonunique_cofactor_grinding.py` | `[OK] c380_vrf_ecvrf_nonunique_cofactor_grinding: torsion-shifted Gamma ground 2 distinct valid VRF betas, prime-subgroup fix rejects PASS` |
| `challenges/c381_threshold_ecdsa_gg18_missing_paillier_range_proof.py` | `[OK] c381_threshold_ecdsa_gg18_missing_paillier_range_proof: recovered b=40486 in 16 wraparound probes, ZK range-proof fix rejects PASS` |
| `challenges/c382_signal_x3dh_missing_opk_replay.py` | `[OK] c382_signal_x3dh_missing_opk_replay: stripped-OPK X3DH replay derived identical SK, replay-cache fix rejects PASS` |
| `challenges/c383_frost_threshold_schnorr_drijvers_parallel.py` | `[OK] c414_frost_threshold_schnorr_drijvers_parallel_attack: unbound nonce linearity extracted sk & forged, FROST binding factor fix blocks PASS` |
| `challenges/c384_eddsa_batch_verify_small_weight_cancellation.py` | `[OK] c384_eddsa_batch_verify_small_weight_cancellation: unit-weight batch accepted 2 invalid sigs via +/-delta cancellation, random-weight fix rejects PASS` |
| `challenges/c385_smart_anomalous_curve_padic_dlog.py` | `[OK] c385_smart_anomalous_curve_padic_dlog: Smart's p-adic lift recovered d=634 on anomalous E(F_1009) in O(log p), non-anomalous check PASS` |
| `challenges/c386_ecdsa_polynonce_quadratic_relation_recovery.py` | `[OK] c386_ecdsa_polynonce_quadratic_relation_recovery: algebraic nonce elimination recovered exact d=663307074, RFC 6979 fix blocks PASS` |
| `challenges/c387_babystep_giantstep_ecdlp_small_subgroup.py` | `[OK] c387_babystep_giantstep_ecdlp_small_subgroup: BSGS solved ECDLP on E(F_65537) recovering d=2358 PASS` |
| `challenges/c388_ecdsa_lattice_biased_msb_hnp_2d.py` | `[OK] c388_ecdsa_lattice_biased_msb_hnp_2d: 2D Gauss lattice reduction recovered exact d=663307074 from 12-bit biased nonces PASS` |
| `challenges/c389_ecdsa_psychic_signature_zero_r_cve_2022_21449.py` | `[OK] c389_ecdsa_psychic_signature_zero_r_cve_2022_21449: (r=0,s=0) forged 50/50 arbitrary messages, strict 1<=r,s<n fix blocked 50/50 PASS` |
| `challenges/c390_dsks_ecdsa_public_key_recovery_claim.py` | `[OK] c390_dsks_ecdsa_public_key_recovery_claim: DSKS crafted pk_bob != pk_alice verifying Alice's exact (r, s), H(pk||m) fix rejects PASS` |
| `challenges/c391_ecdh_twist_security_invalid_curve_leak.py` | `[OK] c391_ecdh_twist_security_invalid_curve_leak: quadratic-twist CRT recovered d=4473357 from 7 twist subgroups, on-curve check rejects PASS` |
| `challenges/c392_tls_logjam_512bit_export_dh_downgrade.py` | `[OK] c392_tls_logjam_512bit_export_dh_downgrade: BSGS recovered downgraded export DH secret x=767241, >=2048-bit policy rejects PASS` |
| `challenges/c393_schnorr_taproot_tweak_missing_even_y.py` | `[OK] c393_schnorr_taproot_tweak_missing_even_y: verified attack/invariant and mitigation PASS` |
| `challenges/c394_x25519_all_zero_shared_secret_check.py` | `[OK] c394_x25519_all_zero_shared_secret_check: zero_accepted=5/5, contributory_ctrl=0/5 PASS` |
| `challenges/c395_solana_ed25519_sysvar_missing_program_id.py` | `[OK] c395_solana_ed25519_sysvar_missing_program_id: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c396_vdf_wesolowski_small_order_element_forgery.py` | `[OK] c396_vdf_wesolowski_small_order_element_forgery: forged=5/5, guarded_ctrl=0/5 PASS` |
| `challenges/c397_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py` | `[OK] c397_mpc_threshold_ecdsa_bitforge_paillier_range_omission: CRT over 5 small Paillier factors recovered exact share x=987654321; fac-proof guard rejects PASS` |
| `challenges/c398_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py` | `[OK] c398_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw: naive H(ss1||ss2) collided under malleable ct1; X-Wing H(ss1||ss2||ct1||ct2||pk) enforces IND-CCA2 PASS` |
| `challenges/c399_wycheproof_ecdsa_p256_strict_der.py` | `[OK] c399_wycheproof_ecdsa_p256_strict_der: OpenSSL accepted valid DER and rejected trailing-garbage & (0,0) PASS` |
| `challenges/c400_wycheproof_x25519_low_order_points.py` | `[OK] c400_wycheproof_x25519_low_order_points: OpenSSL X25519 rejected 3/3 low-order points and accepted valid peer PASS` |
| `challenges/c401_wycheproof_ed25519_rfc8032_conformance.py` | `[OK] c401_wycheproof_ed25519_rfc8032_conformance: OpenSSL Ed25519 matched RFC 8032 §7.1 & rejected tamper PASS` |
| `challenges/c402_rfc7748_x448_conformance.py` | `[OK] c402_rfc7748_x448_conformance: OpenSSL X448 matched DH agreement & rejected all-zero point PASS` |
| `challenges/c403_rfc8032_ed448_conformance.py` | `[OK] c403_rfc8032_ed448_conformance: OpenSSL Ed448 verified signature & rejected 1-bit tamper PASS` |
| `challenges/c404_threshold_ecdsa_mta_abort_guard.py` | `[OK] C404: OK` |
| `challenges/c405_branchy_montgomery_ladder_leak_attack.py` | `[OK] C405: OK` |
| `challenges/c406_ed25519_small_order_malleability_attack.py` | `[OK] C406: OK` |
| `challenges/c407_x25519_all_zero_shared_secret_attack.py` | `[OK] C407: OK` |
| `challenges/c408_curve25519_cofactor8_torsion_leak_attack.py` | `[OK] C408: OK` |
| `challenges/c409_sm2_ecdsa_cross_curve_key_reuse.py` | `[OK] C409: OK` |
| `challenges/c410_ed25519ph_pure_domain_confusion_attack.py` | `[OK] C410: OK` |
| `challenges/c411_ecdsa_zero_r_s_check_omission_attack.py` | `[OK] C411: OK` |
| `challenges/c412_ed448_cofactor4_torsion_injection_attack.py` | `[OK] C412: OK` |
| `challenges/c413_ecdh_point_at_infinity_zero_attack.py` | `[OK] C413: OK` |
| `challenges/c414_schnorr_rogue_key_musig_attack.py` | `[OK] C414: OK` |
| `challenges/c415_ecdsa_nonce_reuse.py` | `[OK] C6 P-256: recovered=1000/1000, neg_ctrl=0/1000 (322.7 ms)` |
| `challenges/c415_ecdsa_nonce_reuse.py` | `[OK] C6 P-384: recovered=1000/1000, neg_ctrl=0/1000 (2361.7 ms)` |
| `challenges/c416_pohlig_hellman.py` | `[OK] C15 Pohlig-Hellman (57-bit smooth p): 50/50 recovered, safeprime_ctrl=0/50 (8.8 ms)` |
| `challenges/c417_invalid_curve_ecdh.py` | `[OK] C16 Invalid-Curve ECDH (5 primes, 15-bit): 10/10 recovered, valid_ctrl=0/10 (1.1 ms)` |
| `challenges/c418_ecdsa_lcg_nonces.py` | `[SKIP] C418 ECDSA LCG Nonces: skipped (fpylll not installed)` |
| `challenges/c419_dh_small_subgroup.py` | `[OK] C38 DH Small-Subgroup Confinement: 20/20 recovered, safe_order_ctrl=0/20 (0.6 ms)` |
| `challenges/c420_schnorr_rogue_key.py` | `[OK] C47 Schnorr Nonce-Reuse & Rogue-Key: reuse=20/20 recovered, rogue_forged=20/20, pop_ctrl=0/20 (0.2 ms)` |
| `challenges/c421_hybrid_x25519_mlkem.py` | `[OK] C64 Hybrid X25519+ML-KEM-768 KEM: 10/10 agreed PASS, single_comp_leak=0/10 (117.7 ms)` |
| `challenges/c422_hybrid_ed25519_mldsa.py` | `[OK] C67 Hybrid Ed25519+ML-DSA-65 Sig: 10/10 verified PASS, tamper_bypass=0/10 (749.2 ms)` |
| `challenges/c423_ecdsa_related_nonce_offset.py` | `[OK] c423_ecdsa_related_nonce_offset: recovered=20/20, csprng_ctrl=0/20` |
| `challenges/c424_ecdsa_small_k_bruteforce.py` | `[OK] c424_ecdsa_small_k_bruteforce: recovered=10/10, csprng_ctrl=0/10` |
| `challenges/c425_bsgs_dlog_32bit.py` | `[OK] c425_bsgs_dlog_32bit: bsgs24_recovered=10/10, large_exp_ctrl=0/10` |
| `challenges/c426_ecdsa_cross_user_nonce_reuse.py` | `[OK] c426_ecdsa_cross_user_nonce_reuse: bob_key_recovered=20/20, csprng_ctrl=0/20` |
| `challenges/c427_elgamal_small_order_gen.py` | `[OK] c427_elgamal_small_order_gen: recovered=20/20 (q=256), full_order_ctrl=0/20` |
| `challenges/c428_dsa_nonce_reuse_recovery.py` | `[OK] c428_dsa_nonce_reuse_recovery: recovered=20/20, distinct_nonce_ctrl=0/20` |
| `challenges/c429_ecdsa_partial_nonce_search.py` | `[OK] c429_ecdsa_partial_nonce_search: recovered=10/10 (8-bit suffix), csprng_ctrl=0/10` |
| `challenges/c430_schnorr_nonce_reuse_recovery.py` | `[OK] c430_schnorr_nonce_reuse_recovery: recovered=20/20, distinct_nonce_ctrl=0/20` |
| `challenges/c431_ecdsa_sighash_single_bug.py` | `[OK] c431_ecdsa_sighash_single_bug: replayed=20/20, bound_sighash_ctrl=0/20` |
| `challenges/c432_ecdsa_pubkey_recovery_ambiguity.py` | `[OK] c432_ecdsa_pubkey_recovery_ambiguity: ambiguous=20/20, bound_v_ctrl=0/20` |
| `challenges/c433_dh_composite_modulus_crt.py` | `[OK] c433_dh_composite_modulus_crt: recovered=10/10, safe_prime_ctrl=0/10` |
| `challenges/c434_ecdsa_cross_domain_k_reuse.py` | `[OK] c434_ecdsa_cross_domain_k_reuse: recovered=20/20, domain_sep_ctrl=0/20` |
| `challenges/c435_ed25519ph_domain_confusion.py` | `[OK] c435_ed25519ph_domain_confusion: cross_mode_forged=20/20, dom2_ctrl=0/20` |
| `challenges/c436_ed25519_cofactor_malleability.py` | `[OK] c436_ed25519_cofactor_malleability: cofactored_malleable=20/20, strict_ctrl=0/20` |
| `challenges/c437_psychic_signatures_cve_2022_21449.py` | `[OK] c437_psychic_signatures_cve_2022_21449: forged=20/20, strict_bounds_ctrl=0/20` |
| `challenges/c438_batch_verify_rogue_cancellation.py` | `[OK] c438_batch_verify_rogue_cancellation: unweighted_forged=20/20, random_weights_ctrl=0/20` |
| `challenges/c439_bleichenbacher_fft_ecdsa.py` | `[OK] C32 Bleichenbacher Fourier ECDSA (P-256, 2-bit bias, m=200): 8-bit key suffix recovered (peak=0.9030), csprng_ctrl=0.0882 PASS (1068.0 ms)` |
| `challenges/c440_secp256k1_glv_endomorphism_fault.py` | `[OK] C440: OK` |
| `challenges/c441_pqc_sidh_castryck_decru_torsion_hint_leak.py` | `[OK] c441_pqc_sidh_castryck_decru_torsion_hint_leak: auxiliary torsion hint leaked exact secret key k=13; torsion-free PQC omits hint PASS` |
| `challenges/c442_pairing_bls12_381_subgroup_check_missing.py` | `[OK] c442_pairing_bls12_381_subgroup_check_missing: verified attack/invariant and mitigation PASS` |
| `challenges/c443_sqisign_quaternion_norm_guard.py` | `[OK] C443 SQIsign Quaternion Norm & Backtracking Guard: verified PASS` |
| `challenges/c444_eip4844_kzg_blob_versioned_hash_guard.py` | `[OK] C444 EIP-4844 KZG Blob Versioned-Hash Guard: verified PASS` |
| `challenges/c445_bls12381_sync_committee_subgroup_guard.py` | `[OK] C445 BLS12-381 Sync-Committee Subgroup Guard: verified PASS` |
| `challenges/c446_verkle_ipa_update_binding_guard.py` | `[OK] C446 Verkle-Tree IPA Commitment-Update Guard: verified PASS` |
| `challenges/c447_eip4844_blob_kzg_versioned_hash.py` | `[OK] C447: OK` |
| `challenges/c448_kzg_toxic_waste_forgery.py` | `[OK] c448_kzg_toxic_waste_forgery: forged_with_tau=20/20, no_tau_ctrl=0/20` |
| `challenges/c449_bls_rogue_key_pop_missing.py` | `[OK] c449_bls_rogue_key_pop_missing: rogue key cancelled victim pk and forged aggregate sig, PoP fix rejects rogue key PASS` |
| `challenges/c450_kzg_missing_trusted_setup_tau_leak.py` | `[OK] c450_kzg_missing_trusted_setup_tau_leak: leaked tau forged fake KZG opening, 2-party MPC Powers-of-Tau fix rejects PASS` |
| `challenges/c451_verkle_tree_ipa_missing_domain_sep.py` | `[OK] c451_verkle_tree_ipa_missing_domain_sep: unseparated Verkle inner/leaf commitments collided, role+depth domain-sep fix isolates PASS` |
| `challenges/c452_sqisign_isogeny_backtracking_leak.py` | `[OK] c452_sqisign_isogeny_backtracking_leak: leaked=5/5, canonical_ctrl=0/5 PASS` |
| `challenges/c453_threshold_bls_dkg_missing_complaint_phase.py` | `[OK] c453_threshold_bls_dkg_missing_complaint_phase: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c454_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py` | `[OK] c454_zk_kzg_trusted_setup_toxic_waste_tau_forgery: degree-6 KZG SRS verified honest opening & forged y_fake=554604360 (true=554603023) via leaked tau PASS` |
| `challenges/c455_bls12_381_naive_rogue_key_attack.py` | `[OK] C455: OK` |
| `challenges/c456_brainpool_a_minus3_jacobian_mismatch_attack.py` | `[OK] C456: OK` |
| `challenges/c457_bls_rogue_key_aggregate_forgery.py` | `[OK] c457_bls_rogue_key_aggregate_forgery: forged=20/20, pop_ctrl=0/20` |
| `challenges/c458_kzg_trusted_setup_tau_leak.py` | `[OK] C714 KZG Toxic-Waste Forgery: leaked_tau_forged=5/5, mpc_ceremony_ctrl=0/5 PASS` |
| `challenges/c459_kzg_degree_bound_forge_attack.py` | `[OK] C883 KZG Degree-Bound Forge (BLS12-381): unguarded=5/5, guarded_ctrl=0/5` |
| `challenges/c460_bls12_381_dst_collision_attack.py` | `[OK] C893 BLS12-381 DST Collision: shared_dst_replayed=5/5, distinct_dst_ctrl=0/5` |
| `challenges/c461_fhe_bgv_noise_flooding_overflow_wrap.py` | `[OK] c461_fhe_bgv_noise_flooding_overflow_wrap: verified attack/invariant and mitigation PASS` |
| `challenges/c462_falcon_ffsampling_floating_point_drift.py` | `[OK] c462_falcon_ffsampling_floating_point_drift: Falcon NTRU Signature Cross-Platform IEEE-754 Rounding Drift verified PASS` |
| `challenges/c463_pqc_qrom_fiat_shamir_rewinding_trapdoor.py` | `[OK] c463_pqc_qrom_fiat_shamir_rewinding_trapdoor: non-binding commitment equivocated across distinct openings; full SHA-256 collapsing commitment binds PASS` |
| `challenges/c464_pqc_mceliece_gjs_reaction_decoding_failure.py` | `[OK] c464_pqc_mceliece_gjs_reaction_decoding_failure: GJS reaction oracle recovered exact secret distances [3, 7, 11]; negligible-DFR FO-KEM leaks none PASS` |
| `challenges/c465_pqc_hybrid_tls_downgrade_binder.py` | `[OK] c465_pqc_hybrid_tls_downgrade_binder: Finished MAC mismatch detects X25519MLKEM768 -> X25519 downgrade PASS` |
| `challenges/c466_fhe_bgv_modulus_switching_noise_scale.py` | `[OK] c466_fhe_bgv_modulus_switching_noise_scale: noise scaled 40->4 preserving m=3 mod 7 PASS` |
| `challenges/c467_hybrid_pqc_tls_downgrade.py` | `[OK] C467 Hybrid PQC-TLS Downgrade: stripped PQ key-share rejected PASS` |
| `challenges/c468_fhe_noise_flooding.py` | `[OK] C468 FHE Noise Flooding: undersized smudging noise rejected PASS` |
| `challenges/c469_hqc_decryption_failure_oracle.py` | `[OK] C469 HQC Decryption Failure: CT re-encryption check PASS` |
| `challenges/c470_mlkem_eta_noise_reuse.py` | `[OK] C470 ML-KEM Noise Reuse: distinct PRF domain-separation nonces PASS` |
| `challenges/c471_bike_qc_mdpc_decoding_failure.py` | `[OK] C471 BIKE QC-MDPC: fixed-iteration CT decoding PASS` |
| `challenges/c472_ntru_prime_round_trip_check.py` | `[OK] C472 NTRU Prime Round-Trip: CT re-encryption verification PASS` |
| `challenges/c473_ckks_rescaling_precision_leak.py` | `[OK] C473 CKKS Rescaling Precision: undersized scale bits rejected PASS` |
| `challenges/c474_tfhe_pbs_lut_overflow.py` | `[OK] C474 TFHE PBS LUT: out-of-bounds LUT index rejected PASS` |
| `challenges/c475_mayo_oil_subspace_guard.py` | `[OK] C475 MAYO Parameter & Subspace Guard: 4/4 NIST parameter sets verified PASS` |
| `challenges/c476_hawk_gram_norm_guard.py` | `[OK] C476 HAWK Lattice-Isomorphism Gram & Norm Guard: verified PASS` |
| `challenges/c477_fndsa_falcon_ntru_norm_guard.py` | `[OK] C477 FN-DSA Falcon L2 Norm-Bound Guard: verified PASS` |
| `challenges/c478_ssh_pq_hybrid_sntrup761_guard.py` | `[OK] C478 SSH PQ-Hybrid KEX Policy Guard: verified PASS` |
| `challenges/c479_surface_code_syndrome_threshold_guard.py` | `[OK] C479 Surface-Code Threshold & Distance Guard: verified PASS` |
| `challenges/c480_pqc_hybrid_tls_keyshare_order_guard.py` | `[OK] C480 TLS 1.3 Hybrid PQ KeyShare HRR Guard: verified PASS` |
| `challenges/c481_mlkem_ek_modulus_check_guard.py` | `[OK] C481 ML-KEM FIPS 203 Sec 7.2 ek Modulus Check Guard: verified PASS` |
| `challenges/c482_mldsa_hedged_randomness_guard.py` | `[OK] C482 ML-DSA Hedged-Randomness Domain Guard: verified PASS` |
| `challenges/c483_slhdsa_ht_root_binding_guard.py` | `[OK] C483 SLH-DSA Hypertree Root-Binding Guard: verified PASS` |
| `challenges/c484_frodokem_matrix_a_domain_guard.py` | `[OK] C484 FrodoKEM Matrix-A Domain-Separation Guard: verified PASS` |
| `challenges/c485_dilithium_sampleinball_bias.py` | `[OK] C485: OK` |
| `challenges/c486_shor_and_resources.py` | `[OK] C12 Shor Sim (N=15, a=7): 7/20 runs factored (62.0 ms)` |
| `challenges/c486_shor_and_resources.py` | `[OK] C12 Shor Sim (N=21, a=2): 6/20 runs factored (59.1 ms)` |
| `challenges/c486_shor_and_resources.py` | `[OK] C12 Shor Sim (N=35, a=2): 7/20 runs factored (19.8 ms)` |
| `challenges/c486_shor_and_resources.py` | `[OK] C12 Shor Sim prime control (N=17, a=3): 0/20 factored PASS` |
| `challenges/c486_shor_and_resources.py` | `[OK] C12 Shor State-Vector QFT (N=143, Q=1024): factored 11 x 13 (1.5 ms)` |
| `challenges/c486_shor_and_resources.py` | `[OK] RSA-2048 Resource Estimate (Gidney & Ekerå, Quantum 5, 433, 2021): ~20M noisy qubits, ~8 hours.` |
| `challenges/c487_cayley_tensor_qubit.py` | `[OK] C29 Cayley Tensor-Cell Qubit (12q, numpy-cpu): unitary_err=6.7e-16, grover_p=0.9999, quant_err=9.4e-04, symp_err=0.0e+00, e8=240, leech=196560, q8_drift=3.80/64, clifford_ghz=64q (6.2 ms)` |
| `challenges/c488_mlkem_fo_implicit_rejection.py` | `[OK] c488_mlkem_fo_implicit_rejection: explicit_oracle=20/20, implicit_ctrl=0/20` |
| `challenges/c489_rlwe_decryption_failure_reaction.py` | `[OK] c489_rlwe_decryption_failure_reaction: recovered=10/10, safe_q_failures=0` |
| `challenges/c490_sphincs_fors_fts_degradation.py` | `[OK] c490_sphincs_fors_fts_degradation: forged_degraded=10/10, single_use_ctrl=0/10` |
| `challenges/c491_ntru_odlyzko_mitm_sparse.py` | `[OK] c491_ntru_odlyzko_mitm_sparse: recovered=5/5, dense_key_ctrl=0/5` |
| `challenges/c492_ckks_li_micciancio_key_recovery.py` | `[OK] c492_ckks_li_micciancio_key_recovery: recovered=10/10, noise_flood_ctrl=0/10` |
| `challenges/c493_uov_oil_subspace_linearization.py` | `[OK] c493_uov_oil_subspace_linearization: oil_zero_form=10/10, non_oil_ctrl=0/10` |
| `challenges/c494_falcon_gaussian_skew_recovery.py` | `[OK] c494_falcon_gaussian_skew_recovery: recovered=10/10, unbiased_sim_ctrl=0/10` |
| `challenges/c495_mlkem_fips203_modulus_check.py` | `[OK] c495_mlkem_fips203_modulus_check: unchecked_accepted=20/20, fips203_ctrl=0/20` |
| `challenges/c496_mldsa_norm_check_forgery.py` | `[OK] c496_mldsa_norm_check_forgery: forged_no_norm=10/10, norm_bound_ctrl=0/10` |
| `challenges/c497_lwe_cpa_bitflip_vs_fo_cca.py` | `[OK] c497_lwe_cpa_bitflip_vs_fo_cca: flipped_cpa=20/20, fo_cca_ctrl=0/20` |
| `challenges/c498_mlkem_cbd_noise_bias.py` | `[OK] c498_mlkem_cbd_noise_bias: dist_biased=10/10, cbd2_ctrl=0/10` |
| `challenges/c499_ring_lwe_cyclic_eval_leak.py` | `[OK] c499_ring_lwe_cyclic_eval_leak: leaked_cyclic=10/10, negacyclic_ctrl=0/10` |
| `challenges/c500_mldsa_missing_ctilde_check.py` | `[OK] c500_mldsa_missing_ctilde_check: forged_no_ctilde=20/20, ctilde_ctrl=0/20` |
| `challenges/c501_ntru_noninvertible_f_ntt.py` | `[OK] c501_ntru_noninvertible_f_ntt: noninv_detected=10/10, strict_inv_ctrl=0/10` |
| `challenges/c502_kyber_fo_implicit_rejection_oracle.py` | `[OK] c502_kyber_fo_implicit_rejection_oracle: recovered all 16 secret coeffs via explicit-rejection oracle, implicit FO fix returns 32B key PASS` |
| `challenges/c503_ckks_fhe_li_micciancio_key_recovery.py` | `[OK] c503_ckks_fhe_li_micciancio_key_recovery: recovered 8-dim secret key via unflooded CKKS decryption, flooding-noise fix blocks PASS` |
| `challenges/c504_falcon_ggh_parallelepiped_signature_leak.py` | `[OK] c504_falcon_ggh_parallelepiped_signature_leak: parallelepiped cov_xy=3.01 (true=3.00) leaks B, isotropic Gaussian fix cov_xy=0.08 PASS` |
| `challenges/c505_bike_qc_mdpc_decoding_failure_gjs_oracle.py` | `[OK] c505_bike_qc_mdpc_decoding_failure_gjs_oracle: recovered exact distance spectrum (8 distances), implicit FO fix leaks 0 PASS` |
| `challenges/c506_uov_multivariate_oil_subspace_linear_leak.py` | `[OK] c506_uov_multivariate_oil_subspace_linear_leak: balanced OV (v=o) exposed invariant oil subspace, unbalanced UOV (v=2o) fix breaks invariance PASS` |
| `challenges/c507_quantum_grover_amplitude_amplification_sqrt_search.py` | `[OK] c507_quantum_grover_amplitude_amplification_sqrt_search: Grover found target=749 in 25 queries (p=0.99946 vs classical 0.0244) PASS` |
| `challenges/c508_cosmos_ibc_light_client_untrusted_header.py` | `[OK] c508_cosmos_ibc_light_client_untrusted_header: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c509_dilithium_mldsa_hint_weight_overflow.py` | `[OK] c509_dilithium_mldsa_hint_weight_overflow: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c510_sphincs_slh_dsa_fors_few_time_reuse.py` | `[OK] c510_sphincs_slh_dsa_fors_few_time_reuse: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c511_hqc_decryption_failure_amplification.py` | `[OK] c511_hqc_decryption_failure_amplification: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c512_fhe_tfhe_bootstrapping_lut_noise.py` | `[OK] c512_fhe_tfhe_bootstrapping_lut_noise: errors=5/5, bounded_ctrl=0/5 PASS` |
| `challenges/c513_quantum_shor_period_finding_modular_order.py` | `[OK] c513_quantum_shor_period_finding_modular_order: factored=5/5, prime_ctrl=0/5 PASS` |
| `challenges/c514_pqc_uov_kipnis_shamir_oil_subspace.py` | `[OK] c606_pqc_uov_kipnis_shamir_oil_subspace_attack: 8x8 balanced OV (v=4, o=4) over F_251 confirmed 4D invariant oil subspace rank([O|M*O])=4; random control >4 PASS` |
| `challenges/c515_pqc_ntru_overstretched_subfield_norm_leak.py` | `[OK] c515_pqc_ntru_overstretched_subfield_norm_leak: Z_q[x]/(x^4+1) subfield norm + Gauss 2D recovered exact (nf, ng)=(1, 1) mod q=1000003 PASS` |
| `challenges/c516_pqc_rlwe_non_spherical_error_bias_distinguisher.py` | `[OK] c516_pqc_rlwe_non_spherical_error_bias_distinguisher: biased_mean=1.498 vs CBD_2 mean=-0.003 over m=400 samples PASS` |
| `challenges/c517_fhe_ckks_ind_cpad_approximate_key_recovery.py` | `[OK] c517_fhe_ckks_ind_cpad_approximate_key_recovery: recovered all 8 coefficients of RLWE secret key in Z_12289[x]/(x^8+1) in 1 query; noise-flooding defeats PASS` |
| `challenges/c518_hybrid_kem_combiner_confusion_attack.py` | `[OK] C518: OK` |
| `challenges/c519_ml_dsa_context_stripping_attack.py` | `[OK] C907 ML-DSA-44 Context Stripping: unscoped=5/5, ctx_pinned_ctrl=0/5` |
| `challenges/c520_ckks_approx_decryption_key_recovery_attack.py` | `[OK] C520: OK` |
| `challenges/c521_bfv_noise_budget_overflow_attack.py` | `[OK] C521: OK` |
| `challenges/c522_mlkem_fo_reencryption_skip_attack.py` | `[OK] C992 ML-KEM-512 FO Implicit Rejection: valid=5/5, tampered_fo_ctrl=0/5` |
| `challenges/c523_mldsa_z_norm_bound_omission_attack.py` | `[OK] C993 ML-DSA-44 z-Norm Check: valid=5/5, forged_norm_ctrl=0/5` |
| `challenges/c524_kyber_ek_coeff_overflow_ntt.py` | `[OK] C524 ML-KEM-512 EK Modulus Check: valid=PASS, coeff=3330 rejected=PASS` |
| `challenges/c525_frodokem_seeda_reuse_precomp_attack.py` | `[OK] C525: OK` |
| `challenges/c526_ntru_ternary_dec_failure_oracle_attack.py` | `[OK] C526: OK` |
| `challenges/c527_mlkem_fo_implicit_rejection.py` | `[OK] C701 ML-KEM-768 FO Timing (5/5 seeds, N=28): min|t_vuln|=8.15 (>4.5), max|t_ct|=1.13 (<4.5) PASS` |
| `challenges/c528_frodokem_decryption_failure_oracle.py` | `[OK] C719 FrodoKEM Failure-Oracle Reaction: recovered=5/5, fo_implicit_ctrl=0/5 PASS` |
| `challenges/c529_cross_syndrome_salt_guard.py` | `[OK] C529 CROSS Salt & Seed-Tree Domain Separation: verified PASS` |
| `challenges/c530_classic_mceliece_syndrome_guard.py` | `[OK] C530 Classic McEliece Syndrome & CT-Length Guard: verified PASS` |
| `challenges/c531_classic_mceliece_goppa_support_leak.py` | `[OK] c531_classic_mceliece_goppa_support_leak: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c532_mceliece_prange_isd.py` | `[OK] c532_mceliece_prange_isd: decoded=5/5, high_weight_ctrl=0/5` |
| `challenges/c533_lms_hss_index_exhaustion_guard.py` | `[OK] C533 LMS/HSS Stateful Leaf Exhaustion Guard: verified PASS` |
| `challenges/c534_xmss_mt_hypertree_state_guard.py` | `[OK] C534 XMSS^MT Hypertree State-Sync Guard: verified PASS` |
| `challenges/c535_lamport_ots_reuse.py` | `[OK] c535_lamport_ots_reuse: verify=2/2, both_preimages_leaked=115/256 (44.9%), ots_reuse_blocked=1/1` |
| `challenges/c536_wots_checksum_forgery.py` | `[OK] c536_wots_checksum_forgery: no_csum_forged=20/20, with_csum_forged=0/20` |
| `challenges/c537_merkle_ots_missing_adrs.py` | `[OK] c537_merkle_ots_missing_adrs: swapped_no_adrs=20/20, adrs_bound_ctrl=0/20` |
| `challenges/c538_xmss_stateful_ots_index_rollback_vm.py` | `[OK] c538_xmss_stateful_ots_index_rollback_vm: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c539_lms_xmss_state_reuse_attack.py` | `[OK] C539: OK` |
| `challenges/c540_xmss_stateful_index_reuse.py` | `[OK] c540_xmss_stateful_index_reuse: forged=10/10, monotonic_idx_ctrl=0/10` |
| `challenges/c541_lamport_ots_complement_extraction.py` | `[OK] c541_lamport_ots_complement_extraction: forged=20/20, one_time_ctrl=0/20` |
| `challenges/c542_xmss_stateful_index_reuse.py` | `[OK] C722 XMSS Index-Reuse Forgery: reused_forged=5/5, monotonic_ctrl=0/5 PASS` |
| `challenges/c543_zk_snark_underconstrained_iszero_gadget.py` | `[OK] c543_zk_snark_underconstrained_iszero_gadget: verified attack/invariant and mitigation PASS` |
| `challenges/c544_zk_stark_fri_low_degree_grinding_weak_pow.py` | `[OK] c544_zk_stark_fri_low_degree_grinding_weak_pow: verified attack/invariant and mitigation PASS` |
| `challenges/c545_groth16_malleability_r_s_rescaling.py` | `[OK] c545_groth16_malleability_r_s_rescaling: Groth16 Proof Malleability via `(A*alpha, B/alpha)` Rescaling verified PASS` |
| `challenges/c546_zk_lasso_jolt_table_decomposition_check.py` | `[OK] c546_zk_lasso_jolt_table_decomposition_check: 16-bit XOR subtable recombination 0x7411 verified PASS` |
| `challenges/c547_zk_plonk_permutation_grand_product_check.py` | `[OK] c547_zk_plonk_permutation_grand_product_check: valid copy-constraint Z==1; violated wire yields Z!=1 PASS` |
| `challenges/c548_plonk_lookup_boundary.py` | `[OK] C548 PlonK/Halo2 Lookup Boundary: non-boolean selector rejected PASS` |
| `challenges/c549_zk_fiat_shamir_transcript_omission.py` | `[OK] C549 ZK Fiat-Shamir Transcript: public-input binding enforced PASS` |
| `challenges/c550_nova_ivc_folding_soundness.py` | `[OK] C550 Nova IVC Folding: relaxed R1CS cross-term binding PASS` |
| `challenges/c551_plonk_permutation_boundary.py` | `[OK] C551 PlonK Permutation: grand-product boundary Z(0)==Z(n)==1 PASS` |
| `challenges/c552_stark_fri_grinding.py` | `[OK] C727 PASS: FRI soundness secure=106b (>=100), under-queried=30b (<80)` |
| `challenges/c553_circom_div_zero_constraint.py` | `[OK] C553 Circom IsZero/Div-by-Zero: constrained inverse witness PASS` |
| `challenges/c554_zkvm_memory_alignment.py` | `[OK] C554 zkVM Memory Alignment: unaligned 32-bit guest read rejected PASS` |
| `challenges/c555_groth16_malleability.py` | `[OK] C555 Groth16 Malleability: duplicate proof-hash replay rejected PASS` |
| `challenges/c556_zk_range_alias_wraparound.py` | `[OK] C556 ZK AliasCheck: canonical < r bit-decomposition enforced PASS` |
| `challenges/c557_logup_pole_soundness_guard.py` | `[OK] C557 LogUp Pole Soundness Guard: verified PASS` |
| `challenges/c558_binius_binary_tower_guard.py` | `[OK] C558 Binius Binary-Tower Packing Guard: verified PASS` |
| `challenges/c559_hypernova_folding_degree_guard.py` | `[OK] C559 HyperNova Folding Degree & Error Guard: verified PASS` |
| `challenges/c560_riscv_zkvm_ecall_witness_guard.py` | `[OK] C560 RISC-V zkVM ecall Witness Guard: verified PASS` |
| `challenges/c561_jolt_lasso_subtable_guard.py` | `[OK] C561 Jolt/Lasso Subtable Chunk Guard: verified PASS` |
| `challenges/c562_spartan_sumcheck_degree_guard.py` | `[OK] C562 Spartan Sum-Check Round Degree & Consistency Guard: verified PASS` |
| `challenges/c563_ultrahonk_permutation_guard.py` | `[OK] C563 UltraHonk Permutation Boundary Guard: verified PASS` |
| `challenges/c564_protogalaxy_vanishing_poly_guard.py` | `[OK] C564 ProtoGalaxy Folding Degree & Vanishing Guard: verified PASS` |
| `challenges/c565_plonky3_batch_fri_domain_guard.py` | `[OK] C565 Plonky3 Batch-FRI Domain & Grinding Guard: verified PASS` |
| `challenges/c566_shplonk_multipoint_opening_guard.py` | `[OK] C566 SHPlonk Multi-Point Opening Guard: verified PASS` |
| `challenges/c567_halo2_custom_gate_degree_guard.py` | `[OK] C567 Halo2 Custom-Gate Degree & Selector Guard: verified PASS` |
| `challenges/c568_zkvm_groth16_wrapper_input_guard.py` | `[OK] C568 zkVM Groth16 Wrapper Journal-Hash Guard: verified PASS` |
| `challenges/c569_fri_pcs_merkle_cap_guard.py` | `[OK] C569 FRI-PCS Merkle-Cap Opening Guard: verified PASS` |
| `challenges/c570_plonk_public_inputs_order_guard.py` | `[OK] C570 PlonK Public-Inputs Transcript-Order Guard: verified PASS` |
| `challenges/c571_zkvm_memory_timestamp_forge.py` | `[OK] C571: OK` |
| `challenges/c572_r1cs_booleanity_omission.py` | `[OK] C572: OK` |
| `challenges/c573_circom_unassigned_output_signal.py` | `[OK] C573: OK` |
| `challenges/c574_halo2_advice_unconstrained_cell.py` | `[OK] C574: OK` |
| `challenges/c575_stark_deep_ali_z_in_domain.py` | `[OK] C575: OK` |
| `challenges/c576_recursive_snark_pasta_field_wrap.py` | `[OK] C576: OK` |
| `challenges/c577_plonk_custom_gate_selector_overlap.py` | `[OK] C577: OK` |
| `challenges/c578_fri_low_degree_query_floor.py` | `[OK] C578: OK` |
| `challenges/c579_plookup_duplicate_table_entry.py` | `[OK] C579: OK` |
| `challenges/c580_zksnark_underconstrained_wrap.py` | `[OK] c580_zksnark_underconstrained_wrap: forged=20/20, range_checked_ctrl=0/20` |
| `challenges/c581_gg18_mta_range_proof_extraction.py` | `[OK] c581_gg18_mta_range_proof_extraction: extracted=10/10, range_proof_ctrl=0/10` |
| `challenges/c582_poseidon_mimc_interpolation.py` | `[OK] c582_poseidon_mimc_interpolation: predicted_2r=5/5, full_8r_ctrl=0/5` |
| `challenges/c583_bulletproofs_zero_challenge.py` | `[OK] c583_bulletproofs_zero_challenge: forged_zero_x=20/20, nonzero_x_ctrl=0/20` |
| `challenges/c584_stark_fri_query_soundness.py` | `[OK] c584_stark_fri_query_soundness: passed_1q=20/20, verified_80q_ctrl=0/20` |
| `challenges/c585_zk_pool_unvalidated_root.py` | `[OK] c585_zk_pool_unvalidated_root: forged_unvalidated=20/20, root_history_ctrl=0/20` |
| `challenges/c586_range_proof_missing_lower_bound.py` | `[OK] c586_range_proof_missing_lower_bound: forged=20/20, unsigned_64_ctrl=0/20` |
| `challenges/c587_groth16_public_input_aliasing.py` | `[OK] c587_groth16_public_input_aliasing: double_spent=20/20, canonical_field_ctrl=0/20` |
| `challenges/c588_zk_public_nullifier_linkability.py` | `[OK] c588_zk_public_nullifier_linkability: linked_public=20/20, secret_nullifier_ctrl=0/20` |
| `challenges/c589_plonk_fiat_shamir_missing_public_inputs.py` | `[OK] c589_plonk_fiat_shamir_missing_public_inputs: forged proof without witness via unpinned Fiat-Shamir, full-transcript fix rejects PASS` |
| `challenges/c590_bulletproofs_unconstrained_bit_decomposition.py` | `[OK] c590_bulletproofs_unconstrained_bit_decomposition: forged negative-amount range proof without Booleanity check, b*(b-1)=0 fix rejects PASS` |
| `challenges/c591_ring_signature_missing_key_image_double_spend.py` | `[OK] c591_ring_signature_missing_key_image_double_spend: torsion-shifted key image double-spent UTXO, prime-subgroup fix rejects PASS` |
| `challenges/c592_monero_bulletproof_plus_transcript_sep.py` | `[OK] c592_monero_bulletproof_plus_transcript_sep: unsep=5/5, domain_ctrl=0/5 PASS` |
| `challenges/c593_halo2_ipa_missing_blind_zero_knowledge.py` | `[OK] c593_halo2_ipa_missing_blind_zero_knowledge: unblinded=5/5, blinded_ctrl=0/5 PASS` |
| `challenges/c594_nova_folding_missing_cross_term_commit.py` | `[OK] c594_nova_folding_missing_cross_term_commit: forged=5/5, bound_ctrl=0/5 PASS` |
| `challenges/c595_plonk_permutation_copy_constraint_missing.py` | `[OK] c595_plonk_permutation_copy_constraint_missing: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c596_zk_r1cs_underconstrained_num2bits_alias.py` | `[OK] c596_zk_r1cs_underconstrained_num2bits_alias: x=3 aliased as x+p=254 in 8-bit Num2Bits; Num2Bits_strict rejects PASS` |
| `challenges/c597_zk_stark_air_missing_boundary_constraint.py` | `[OK] c597_zk_stark_air_missing_boundary_constraint: forged output 2324 (true=987) accepted without boundary check; full AIR rejects PASS` |
| `challenges/c598_zk_logup_multiplicity_overflow_soundness.py` | `[OK] c598_zk_logup_multiplicity_overflow_soundness: 101 copies of bogus=99 cancelled mod 101 in LogUp grand-sum; witness_len < p guard rejects PASS` |
| `challenges/c599_zk_hypernova_folding_missing_slack_error_term.py` | `[OK] c599_zk_hypernova_folding_missing_slack_error_term: forged E'=28 hid invalid folded witness; strict E'==E1+r*T+r^2*E2 (9986) rejects PASS` |
| `challenges/c600_plonk_copy_constraint_wiring_guard.py` | `[OK] C600: OK` |
| `challenges/c601_groth16_ic_length_match_guard.py` | `[OK] C601: OK` |
| `challenges/c602_halo2_lookup_table_range_guard.py` | `[OK] C602: OK` |
| `challenges/c603_nova_ivc_step_counter_guard.py` | `[OK] C603: OK` |
| `challenges/c604_stark_air_transition_degree_guard.py` | `[OK] C604: OK` |
| `challenges/c605_hypernova_crossterm_omission_attack.py` | `[OK] C605: OK` |
| `challenges/c606_groth16_alpha_beta_rerandomize_attack.py` | `[OK] C606: OK` |
| `challenges/c607_plonk_fiat_shamir_last_challenge.py` | `[OK] c607_plonk_fiat_shamir_last_challenge: forged_weak=20/20, bound_z_ctrl=0/20` |
| `challenges/c608_groth16_proof_malleability.py` | `[OK] c608_groth16_proof_malleability: malleated_hash=20/20, nullifier_ctrl=0/20` |
| `challenges/c609_lookup_plookup_missing_table_commitment.py` | `[OK] C570 Plookup Missing Table Commitment: unpinned_forged=5/5, pinned_ctrl=0/5, recurrence_ctrl=0/5` |
| `challenges/c610_zk_fri_low_degree_proximity_gap_forgery.py` | `[OK] c610_zk_fri_low_degree_proximity_gap_forgery: deg-5 poly folded to deg-0 under fixed alpha=42; Fiat-Shamir alpha=6752 exposes deg-2 PASS` |
| `challenges/c611_gg20_paillier_range_proof.py` | `[OK] C733 GG20 Paillier MtA BitForge: extracted=5/5, range_proof_ctrl=0/5 PASS` |
| `challenges/c612_garbled_circuits_free_xor_delta_lsb.py` | `[OK] c612_garbled_circuits_free_xor_delta_lsb: Yao Garbled Circuits Free-XOR Global `Delta` LSB=1 Requirement verified PASS` |
| `challenges/c613_secret_sharing_proactive_refresh_zero_poly.py` | `[OK] c613_secret_sharing_proactive_refresh_zero_poly: Proactive Secret Sharing Non-Zero Constant-Term Refresh Bug verified PASS` |
| `challenges/c614_mpc_psi_ca_malicious_receiver_size_probe.py` | `[OK] c614_mpc_psi_ca_malicious_receiver_size_probe: 50x duplicate probe amplified PSI-CA count to 50; deduplicated set-intersection caps at 1 PASS` |
| `challenges/c615_mpc_beaver_triple_reuse_leak.py` | `[OK] c615_mpc_beaver_triple_reuse_leak: reused Beaver triple leaked exact x2-x1; fresh triple hides PASS` |
| `challenges/c616_threshold_eddsa_abort_bias.py` | `[OK] C616 Threshold EdDSA: pre-committed R-share binding PASS` |
| `challenges/c617_dkg_pop_rogue_key.py` | `[OK] C617 DKG PoP: rogue-key without valid PoP rejected PASS` |
| `challenges/c618_shamir_feldman_vss.py` | `[OK] C44 Shamir Secret Sharing + Feldman VSS (3-of-5): 20/20 recovered, forged_vss_rejected=20/20 (0.3 ms)` |
| `challenges/c619_shamir_biased_coeff.py` | `[OK] C56 Shamir Biased-Coeff Leak (t-1=1): 20/20 narrowed, full_field_ctrl=0/20 PASS (0.1 ms)` |
| `challenges/c620_elgamal_malleability_reuse.py` | `[OK] C83 ElGamal Malleability & Nonce-Reuse: mall=20/20, reuse=20/20, unique_ctrl=0/20 PASS (0.2 ms)` |
| `challenges/c621_paillier_malleability.py` | `[OK] C85 Paillier Additive Malleability: 20/20 forged E(m1+m2), hmac_ctrl=0/20 PASS (12.5 ms)` |
| `challenges/c622_shamir_share_refresh.py` | `[OK] c622_shamir_share_refresh: refreshed_ok=20/20, mixed_epoch_leak=0/20` |
| `challenges/c623_shamir_threshold_boundary.py` | `[OK] c623_shamir_threshold_boundary: t3_recovered=20/20, tm1_ctrl=0/20` |
| `challenges/c624_shamir_tompa_woll_cheating.py` | `[OK] c624_shamir_tompa_woll_cheating: silent_corrupt=20/20, feldman_vss_ctrl=0/20` |
| `challenges/c625_paillier_evoting_ballot_stuffing.py` | `[OK] c625_paillier_evoting_ballot_stuffing: stuffed=20/20, zk_01_ctrl=0/20` |
| `challenges/c626_musig1_ksum_vs_musig2.py` | `[OK] c626_musig1_ksum_vs_musig2: forged_musig1=10/10, musig2_ctrl=0/10` |
| `challenges/c627_lagrange_duplicate_x_dos.py` | `[OK] c627_lagrange_duplicate_x_dos: naive_crashed=20/20, validated_ctrl=0/20` |
| `challenges/c628_dkg_missing_complaint_bias.py` | `[OK] c628_dkg_missing_complaint_bias: biased_last_mover=20/20, vss_complaint_ctrl=0/20` |
| `challenges/c629_threshold_partial_sig_sabotage.py` | `[OK] c629_threshold_partial_sig_sabotage: sabotaged=20/20, per_share_verify_ctrl=0/20` |
| `challenges/c630_wesolowski_vdf_prover_prime.py` | `[OK] c630_wesolowski_vdf_prover_prime: forged_prover_l=20/20, fs_prime_ctrl=0/20` |
| `challenges/c631_shamir_degenerate_zero_slope.py` | `[OK] c631_shamir_degenerate_zero_slope: leaked_deg0=20/20, proper_rand_coeff_ctrl=0/20` |
| `challenges/c632_elgamal_small_subgroup_confinement.py` | `[OK] c632_elgamal_small_subgroup_confinement: recovered x=647762 via 11 small subgroups, fixed rejects all 11 PASS` |
| `challenges/c633_shamir_unverified_share_cheating.py` | `[OK] c633_shamir_unverified_share_cheating: Tompa-Woll share delta biased secret to target, Feldman VSS caught tampered share PASS` |
| `challenges/c634_verifiable_delay_function_pietrzak_soundness_bug.py` | `[OK] c634_verifiable_delay_function_pietrzak_soundness_bug: unpinned midpoint + sign-flip forged VDF output y' != y, canonical bound fix rejects PASS` |
| `challenges/c635_ot_chou_orlandi_missing_sender_check.py` | `[OK] c635_ot_chou_orlandi_missing_sender_check: B=1 and B=A collapsed OT keys to H(1), subgroup+exclusion fix rejects PASS` |
| `challenges/c636_sse_deterministic_trapdoor_frequency_inference.py` | `[OK] c636_sse_deterministic_trapdoor_frequency_inference: frequency attack recovered 5/5 keywords, uniform-bucket padding fix hides all PASS` |
| `challenges/c637_paillier_threshold_missing_zero_share_check.py` | `[OK] c637_paillier_threshold_missing_zero_share_check: corrupted partial decryption silently biased output, Chaum-Pedersen DLEQ fix rejects PASS` |
| `challenges/c638_shamir_zero_x_coordinate_secret_leak.py` | `[OK] c638_shamir_zero_x_coordinate_secret_leak: 0-indexed share leaked f(0)=S directly, 1-indexed validation fix prevents PASS` |
| `challenges/c639_lagrange_duplicate_index_zero_div.py` | `[OK] c639_lagrange_duplicate_index_zero_div: duplicate index crashed unguarded Lagrange combiner, distinct-index validation fix rejects cleanly PASS` |
| `challenges/c640_elgamal_malleable_ciphertext_homomorphism.py` | `[OK] c640_elgamal_malleable_ciphertext_homomorphism: multiplicative malleability recovered exact m via CCA oracle, ECIES MAC fix rejects PASS` |
| `challenges/c641_shamir_blind_homomorphic_secret_mutation.py` | `[OK] c641_shamir_blind_homomorphic_secret_mutation: blind local share transform mutated S -> 2S+777 without learning S, Feldman VSS rejects PASS` |
| `challenges/c642_mpc_spdz_missing_mac_check_active_cheat.py` | `[OK] c642_mpc_spdz_missing_mac_check_active_cheat: unchecked=5/5, mac_ctrl=0/5 PASS` |
| `challenges/c643_oblivious_ram_path_oram_stash_overflow.py` | `[OK] c643_oblivious_ram_path_oram_stash_overflow: early_leaks=5/5, ct_scan_ctrl=0/5 PASS` |
| `challenges/c644_verifiable_encryption_missing_dleq_binding.py` | `[OK] c644_verifiable_encryption_missing_dleq_binding: unbound=5/5, dleq_ctrl=0/5 PASS` |
| `challenges/c645_group_signature_revocation_list_bypass.py` | `[OK] c645_group_signature_revocation_list_bypass: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c646_attribute_based_encryption_collusion_test.py` | `[OK] c646_attribute_based_encryption_collusion_test: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c647_proxy_reencryption_bidirectional_abuse.py` | `[OK] c647_proxy_reencryption_bidirectional_abuse: reversed=5/5, unidir_ctrl=0/5 PASS` |
| `challenges/c648_timelock_puzzle_rsw_missing_phi_wipe.py` | `[OK] c648_timelock_puzzle_rsw_missing_phi_wipe: bypassed=5/5, wiped_ctrl=0/5 PASS` |
| `challenges/c649_commit_reveal_front_running_missing_salt.py` | `[OK] c649_commit_reveal_front_running_missing_salt: unsalted=5/5, salted_ctrl=0/5 PASS` |
| `challenges/c650_sealed_bid_auction_missing_deposit_abort.py` | `[OK] c650_sealed_bid_auction_missing_deposit_abort: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c651_randomness_beacon_last_revealer_bias.py` | `[OK] c651_randomness_beacon_last_revealer_bias: biased=5/5, vrf_ctrl=0/5 PASS` |
| `challenges/c652_mpc_frost_musig2_rogue_key_aggregation.py` | `[OK] c622_mpc_frost_musig2_rogue_key_aggregation_attack: rogue key X2=g^d*X1^-1 cancelled victim in naive multisig; MuSig2 KeyAgg coefficients a_i=H(L||X_i) block PASS` |
| `challenges/c653_mpc_ot_chou_orlandi_malleability_check.py` | `[OK] c653_mpc_ot_chou_orlandi_malleability_check: B=1 collapsed OT key k0=H(1); prime-order subgroup check (1<B<p, B^q==1) rejects PASS` |
| `challenges/c654_tuf_root_rotation_threshold_guard.py` | `[OK] C654: OK` |
| `challenges/c655_dkg_rogue_key_biasing_attack.py` | `[OK] C655: OK` |
| `challenges/c656_feldman_vss_share_substitution_attack.py` | `[OK] C656: OK` |
| `challenges/c657_shamir_additive_malleability.py` | `[OK] c657_shamir_additive_malleability: shifted=20/20, feldman_vss_ctrl=0/20` |
| `challenges/c658_paillier_reused_r_leak.py` | `[OK] c658_paillier_reused_r_leak: recovered=20/20, fresh_r_ctrl=0/20` |
| `challenges/c659_elgamal_ciphertext_malleability.py` | `[OK] c659_elgamal_ciphertext_malleability: malleated=20/20, aesgcm_ctrl=0/20` |
| `challenges/c660_frost_ros_concurrent_forgery.py` | `[OK] c660_frost_ros_concurrent_forgery: ros_forged=10/10, frost_binding_ctrl=0/10` |
| `challenges/c661_mpc_beaver_triple_reuse.py` | `[OK] C737 MPC Beaver Triple Reuse: recovered=5/5, single_use_ctrl=0/5 PASS` |
| `challenges/c662_dtls_cookie_exchange_stateless_dos.py` | `[OK] c662_dtls_cookie_exchange_stateless_dos: DTLS 1.3 Stateless HelloRetryRequest Cookie DoS Protection verified PASS` |
| `challenges/c663_bluetooth_ble_knob_entropy_downgrade.py` | `[OK] c663_bluetooth_ble_knob_entropy_downgrade: Bluetooth KNOB (CVE-2019-9506) 1-Byte Key-Entropy Negotiation Downgrade verified PASS` |
| `challenges/c664_hpke_rfc9180_export_context_binding.py` | `[OK] c664_hpke_rfc9180_export_context_binding: empty context collided keys; domain-separated exporter_context isolates PASS` |
| `challenges/c665_noise_protocol_ik_kci_ephemeral_binding.py` | `[OK] c665_noise_protocol_ik_kci_ephemeral_binding: ee||es||se Noise IK transcript separates from static-only KCI key PASS` |
| `challenges/c666_wireguard_cookie_mac2_under_load_dos.py` | `[OK] c666_wireguard_cookie_mac2_under_load_dos: rejected spoofed/missing MAC2 under load; accepted IP-bound MAC2 PASS` |
| `challenges/c667_ssh_ca_missing_principals_wildcard_bypass.py` | `[OK] c667_ssh_ca_missing_principals_wildcard_bypass: empty principals matched root in lax check; strict allowlist rejects PASS` |
| `challenges/c668_tee_tcb_downgrade.py` | `[OK] C668 TEE Attestation: stale TCB SVN & unbound report_data rejected PASS` |
| `challenges/c669_mls_epoch_fork_race.py` | `[OK] C669 MLS Epoch Fork: monotonic epoch & duplicate commit rejected PASS` |
| `challenges/c670_pq3_ratchet_desync_guard.py` | `[OK] C670 PQ3 Ratchet Epoch & Desync Guard: verified PASS` |
| `challenges/c671_tls_ech_retry_configs_guard.py` | `[OK] C671 TLS ECH retry_configs Downgrade Guard: verified PASS` |
| `challenges/c672_quic_0rtt_anti_replay_strike_guard.py` | `[OK] C672 QUIC 0-RTT Strike-Register Guard: verified PASS` |
| `challenges/c673_mls_external_proposal_auth_guard.py` | `[OK] C673 MLS External-Proposal Sender-Auth Guard: verified PASS` |
| `challenges/c674_megolm_ratchet_forward_secrecy_guard.py` | `[OK] C674 Megolm Ratchet Forward-Secrecy Guard: verified PASS` |
| `challenges/c675_ssh_krl_revoked_serial_guard.py` | `[OK] C675 SSH KRL Revoked Serial & Key-Hash Guard: verified PASS` |
| `challenges/c676_double_ratchet_max_skip_dos.py` | `[OK] C676: OK` |
| `challenges/c677_rpki_roa_maxlength_hijack.py` | `[OK] C677: OK` |
| `challenges/c678_quic_address_amplification.py` | `[OK] C678: OK` |
| `challenges/c679_starttls_buffer_injection.py` | `[OK] C679: OK` |
| `challenges/c680_ssh_terrapin_prefix_truncation.py` | `[OK] C680: OK` |
| `challenges/c681_quic_version_negotiation_downgrade.py` | `[OK] C681: OK` |
| `challenges/c682_ssh_terrapin_cve_2023_48795.py` | `[OK] c682_ssh_terrapin_cve_2023_48795: truncated=20/20, strict_kex_ctrl=0/20` |
| `challenges/c683_crime_breach_compression_oracle.py` | `[OK] c683_crime_breach_compression_oracle: recovered=10/10, no_compression_ctrl=0/10` |
| `challenges/c684_reflection_attack_role_sep.py` | `[OK] c684_reflection_attack_role_sep: reflected=20/20, role_sep_ctrl=0/20` |
| `challenges/c685_quic_retry_token_forgery.py` | `[OK] c685_quic_retry_token_forgery: forged_plain=20/20, aead_bound_ctrl=0/20` |
| `challenges/c686_mls_treekem_confirmation_fork.py` | `[OK] c686_mls_treekem_confirmation_fork: forked_unchecked=20/20, conf_tag_ctrl=0/20` |
| `challenges/c687_tls13_keyupdate_seq_reset.py` | `[OK] c687_tls13_keyupdate_seq_reset: leaked_non_atomic=20/20, rfc8446_ctrl=0/20` |
| `challenges/c688_tls12_triple_handshake_ems.py` | `[OK] c688_tls12_triple_handshake_ems: synced_no_ems=20/20, rfc7627_ems_ctrl=0/20` |
| `challenges/c689_lwr_rounding_noise_recovery.py` | `[OK] c689_lwr_rounding_noise_recovery: recovered_no_round=10/10, proper_lwr_ctrl=0/10` |
| `challenges/c690_tls_wildcard_rfc6125.py` | `[OK] c690_tls_wildcard_rfc6125: bypassed_naive=20/20, rfc6125_ctrl=0/20` |
| `challenges/c691_tls_static_stekey_fs_break.py` | `[OK] c691_tls_static_stekey_fs_break: decrypted_static=20/20, rotated_stekey_ctrl=0/20` |
| `challenges/c692_cached_ephemeral_dh_leak.py` | `[OK] c692_cached_ephemeral_dh_leak: compromised_cached=20/20, fresh_ephemeral_ctrl=0/20` |
| `challenges/c693_noise_protocol_rekey_nonce_wraparound.py` | `[OK] c693_noise_protocol_rekey_nonce_wraparound: nonce wraparound leaked full plaintext, automatic Rekey() ratchet fix prevents reuse PASS` |
| `challenges/c694_mls_treekem_stale_leaf_key_reuse.py` | `[OK] c694_mls_treekem_stale_leaf_key_reuse: evicted member decrypted post-removal epoch via stale root, fresh path-rotation fix blocks PASS` |
| `challenges/c695_hpke_export_empty_context_cross_protocol.py` | `[OK] c695_hpke_export_empty_context_cross_protocol: empty exporter_context collided keys across sub-protocols, domain-separated fix isolates PASS` |
| `challenges/c696_ssh_terrapin_prefix_truncation_cve_2023_48795.py` | `[OK] c696_ssh_terrapin_prefix_truncation_cve_2023_48795: Terrapin silently stripped EXT_INFO with aligned seqnos, strict_kex fix aborts PASS` |
| `challenges/c697_spake2_missing_identity_transcript_ukc.py` | `[OK] c697_spake2_missing_identity_transcript_ukc: omitted peer identities allowed UKS key match, RFC 9382 identity-bound transcript fix isolates PASS` |
| `challenges/c698_double_ratchet_skipped_key_dos.py` | `[OK] c698_double_ratchet_skipped_key_dos: forged header forced 5000 KDF steps, jump-limit=1000 fix rejects with 0 steps PASS` |
| `challenges/c699_oauth2_pkce_downgrade_bypass.py` | `[OK] c699_oauth2_pkce_downgrade_bypass: plain downgrade & missing verifier bypassed PKCE, strict S256 fix rejects PASS` |
| `challenges/c700_crime_breach_compression_oracle_secret_recovery.py` | `[OK] c700_crime_breach_compression_oracle_secret_recovery: CRIME/BREACH recovered 'session=K9X2' via ciphertext length alone, no-compress fix leaks 0 PASS` |
| `challenges/c701_post_quantum_hybrid_combiner_downgrade.py` | `[OK] c701_post_quantum_hybrid_combiner_downgrade: naive=5/5, xwing_ctrl=0/5 PASS` |
| `challenges/c702_tls13_0rtt_replay_anti_replay_cache.py` | `[OK] c532_tls13_0rtt_early_data_replay: replayed=5/5, strike_ctrl=0/5 PASS` |
| `challenges/c703_quic_initial_packet_amplification_3x_cap.py` | `[OK] c533_quic_initial_amplification_cap: amplified=5/5, capped_ctrl=0/5 PASS` |
| `challenges/c704_http3_qpack_compression_breach_sidechannel.py` | `[OK] c535_http3_qpack_compression_oracle: leaks=5/5, padded_ctrl=0/5 PASS` |
| `challenges/c705_grpc_mtls_missing_san_uri_verification.py` | `[OK] c705_grpc_mtls_missing_san_uri_verification: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c706_crl_missing_crl_number_rollback.py` | `[OK] c706_crl_missing_crl_number_rollback: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c707_ipsec_ikev2_null_auth_downgrade.py` | `[OK] c707_ipsec_ikev2_null_auth_downgrade: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c708_bgpsec_rpki_roa_missing_maxlength.py` | `[OK] c708_bgpsec_rpki_roa_missing_maxlength: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c709_asn1_ber_vs_der_signature_malleability.py` | `[OK] c709_asn1_ber_vs_der_signature_malleability: redundant-0x00 BER sig (13B vs 12B DER) accepted by lax parser; strict DER rejects PASS` |
| `challenges/c710_e2ee_mls_treekem_blank_node_epoch_fork.py` | `[OK] c710_e2ee_mls_treekem_blank_node_epoch_fork: forked ratchet tree produced identical epoch key without GroupContext; RFC 9420 tree_hash binding diverges keys PASS` |
| `challenges/c711_auth_oauth2_pkce_downgrade_plain_bypass.py` | `[OK] c711_auth_oauth2_pkce_downgrade_plain_bypass: intercepted plain challenge redeemed code; mandatory S256 verifier rejects downgrade PASS` |
| `challenges/c712_auth_opaque_pake_error_oracle_enumeration.py` | `[OK] c712_auth_opaque_pake_error_oracle_enumeration: USER_NOT_FOUND leaked valid accounts; deterministic fake-envelope response eliminates enumeration PASS` |
| `challenges/c713_oauth_pkce_downgrade_replay_guard.py` | `[OK] C713: OK` |
| `challenges/c714_tls_0rtt_session_ticket_replay_guard.py` | `[OK] C714: OK` |
| `challenges/c715_mls_treekem_unmerged_leaf_desync_attack.py` | `[OK] C715: OK` |
| `challenges/c716_noise_prologue_bypass_mitm_attack.py` | `[OK] C716: OK` |
| `challenges/c717_fiat_shamir_transcript_grinding_attack.py` | `[OK] C717: OK` |
| `challenges/c718_crime_breach_compression_oracle_attack.py` | `[OK] C718: OK` |
| `challenges/c719_ble_knob_entropy_downgrade_attack.py` | `[OK] C719: OK` |
| `challenges/c720_5g_suci_null_scheme_downgrade_attack.py` | `[OK] C720: OK` |
| `challenges/c721_emv_unpredictable_number_replay_attack.py` | `[OK] C721: OK` |
| `challenges/c722_spdm_vca_transcript_downgrade_attack.py` | `[OK] C722: OK` |
| `challenges/c723_tls13_psk_binder_truncation_attack.py` | `[OK] C723: OK` |
| `challenges/c724_noise_ik_kci_static_compromise_attack.py` | `[OK] C724: OK` |
| `challenges/c725_hpke_context_binding.py` | `[OK] c725_hpke_context_binding: unbound_replay=10/10, bound_valid=10/10, bound_replay=0/10` |
| `challenges/c726_srp_zero_key_bypass.py` | `[OK] c726_srp_zero_key_bypass: unvalidated_bypassed=20/20, rfc5054_ctrl=0/20` |
| `challenges/c727_dh_unauthenticated_mitm.py` | `[OK] c727_dh_unauthenticated_mitm: mitm_intercepted=20/20, ed25519_auth_ctrl=0/20` |
| `challenges/c728_double_ratchet_skip_replay.py` | `[OK] c728_double_ratchet_skip_replay: replayed_buggy=20/20, safe_ratchet_ctrl=0/20` |
| `challenges/c729_noise_kci_impersonation.py` | `[OK] c729_noise_kci_impersonation: kci_impersonated=20/20, noise_ik_ctrl=0/20` |
| `challenges/c730_tls13_0rtt_early_data_replay.py` | `[OK] c730_tls13_0rtt_early_data_replay: replayed=20/20, strike_register_ctrl=0/20` |
| `challenges/c731_wireguard_cookie_reply_mac1_dos_bypass.py` | `[OK] c731_wireguard_cookie_reply_mac1_dos_bypass: spoofed flood forced 200/200 DH ops, stateless mac2 cookie fix forced 0/200 PASS` |
| `challenges/c732_ct_asm_expanded_symbol_gate.py` | `[OK] c732_ct_asm_expanded_symbol_gate: CT ASM GATE PASS: 28 scalar c_ct_* symbols verified branchless (0 jcc)` |
| `challenges/c733_aes_cbc_lucky13_mac_then_encrypt_timing.py` | `[OK] c733_aes_cbc_lucky13_mac_then_encrypt_timing: verified Lucky13 55B/56B SHA-256 block-boundary leak and EtM fix PASS` |
| `challenges/c734_ecdsa_ladderleak_1bit_nonce_fourier.py` | `[OK] c734_ecdsa_ladderleak_1bit_nonce_fourier: ECDSA LadderLeak Sub-1-Bit Nonce Bias Fourier Recovery verified PASS` |
| `challenges/c735_tor_onion_v3_key_blinding_unlinkability.py` | `[OK] c735_tor_onion_v3_key_blinding_unlinkability: Tor v3 Onion Service Periodic Key Blinding Unlinkability verified PASS` |
| `challenges/c736_ct_compiler_cmov_to_jcc_value_barrier.py` | `[OK] c736_ct_compiler_cmov_to_jcc_value_barrier: verified 28 compiled scalar c_ct_* symbols in libcrypto_kernels.so contain 0 jcc PASS` |
| `challenges/c737_ct_log_missing_sct_split_view.py` | `[OK] c684_ct_log_missing_sct_split_view_attack: rejected <2 distinct CT log operators; accepted >=2 diverse SCTs PASS` |
| `challenges/c738_bft_consensus_equivocation_slashing_proof.py` | `[OK] c738_bft_consensus_equivocation_slashing_proof: detected conflicting (h=100,r=1) votes; honest height progression clean PASS` |
| `challenges/c739_gofetch_dmp_pointer_blinding_guard.py` | `[OK] C739 GoFetch/DMP Pointer Blinding & DIT Guard: verified PASS` |
| `challenges/c740_kyberslash_ct_div_guard.py` | `[OK] C740 KyberSlash Division-Free CT Compression: 3329/3329 exact PASS` |
| `challenges/c741_mldsa_rejection_bound_ct_guard.py` | `[OK] C741 ML-DSA Constant-Time ||z||_inf Norm Check: verified PASS` |
| `challenges/c742_bike_qc_mdpc_ct_decoder_guard.py` | `[OK] C742 BIKE QC-MDPC Fixed-Iteration CT Decoder Guard: verified PASS` |
| `challenges/c743_hqc_fo_reencrypt_ct_guard.py` | `[OK] C743 HQC FO Constant-Time Implicit Rejection Guard: verified PASS` |
| `challenges/c744_ntru_ct_poly_mul_guard.py` | `[OK] C744 NTRU Constant-Time Polynomial Multiplication Guard: verified PASS` |
| `challenges/c745_ct_constant_time_memzero_guard.py` | `[OK] C745 Constant-Time Secret-Buffer Zeroization Guard: verified PASS` |
| `challenges/c746_compiler_o2_ct_branch_elimination.py` | `[OK] C746: OK` |
| `challenges/c747_ieee754_subnormal_timing_leak.py` | `[OK] C747: OK` |
| `challenges/c748_ecdsa_minerva_k_bitlength_bias.py` | `[OK] C748: OK` |
| `challenges/c749_ecdsa_ladderleak_fourier_bias.py` | `[OK] C749: OK` |
| `challenges/c750_div_early_exit_timing_leak.py` | `[OK] C750: OK` |
| `challenges/c751_zero_value_mul_fastpath.py` | `[OK] C751: OK` |
| `challenges/c752_mceliece_berlekamp_massey_timing.py` | `[OK] C752: OK` |
| `challenges/c753_bike_mdpc_decoder_iter_timing.py` | `[OK] C753: OK` |
| `challenges/c754_nan_boxing_type_confusion_timing.py` | `[OK] C754: OK` |
| `challenges/c755_cache_bank_4k_conflict_timing.py` | `[OK] C755: OK` |
| `challenges/c756_rsa_blinding.py` | `[OK] C46 RSA Blinding Mitigation (1024-bit): 50/50 exact unblind, unique_internal_inputs=50/50 PASS (284.4 ms)` |
| `challenges/c757_ct_sbox_lookup.py` | `[OK] C59 Constant-Time C++20 S-Box: 256/256 exact, dudect_|t|=0.66 (ratio=1.07x) PASS (2.3 ms)` |
| `challenges/c758_ct_select_u64.py` | `[OK] C65 Constant-Time C++20 select_u64: 10000/10000 exact PASS (51.4 ms)` |
| `challenges/c759_ct_cswap_u64.py` | `[OK] C76 Constant-Time C++20 cswap: 10000/10000 exact, welch_|t|=0.63 (ratio=1.00x) PASS (37.1 ms)` |
| `challenges/c760_ct_add_sub_mod64.py` | `[OK] C80 Constant-Time C++20 add/sub_mod64: 10000/10000 exact PASS (30.6 ms)` |
| `challenges/c761_ct_mul_inv_mod64.py` | `[OK] C81 Constant-Time C++20 mul/inv_mod64: 5000/5000 exact PASS (57.5 ms)` |
| `challenges/c762_ct_eq_lt_u64.py` | `[OK] C88 Constant-Time C++20 eq/lt_u64: 10000/10000 + 36 edges exact PASS (8.8 ms)` |
| `challenges/c763_ct_zero_nonzero.py` | `[OK] C89 Constant-Time C++20 zero/nonzero: 10000/10000 + 6 edges exact PASS (7.6 ms)` |
| `challenges/c764_ct_memzero.py` | `[OK] c764_ct_memzero: nonzero_before=63/64, nonzero_after=0/64, sizes_wiped=256/256` |
| `challenges/c765_ct_memcpy_if.py` | `[OK] c765_ct_memcpy_if: exact=1000/1000, timing_smoke_ratio=0.86x PASS` |
| `challenges/c766_ct_cswap_bytes.py` | `[OK] c766_ct_cswap_bytes: exact=1000/1000, timing_smoke_ratio=0.91x PASS` |
| `challenges/c767_ct_minmax_u64.py` | `[OK] c767_ct_minmax_u64: random=10000/10000, edges=36/36 PASS` |
| `challenges/c768_ct_rotate_u64.py` | `[OK] c768_ct_rotate_u64: random=10000/10000, edges=40/40 PASS` |
| `challenges/c769_ct_bswap_popcount64.py` | `[OK] c769_ct_bswap_popcount64: random=10000/10000, edges=7/7 PASS` |
| `challenges/c770_ct_clz_ctz64.py` | `[OK] c770_ct_clz_ctz64: random=10000/10000, edges=66/66 PASS` |
| `challenges/c771_ct_absdiff_satsub_u64.py` | `[OK] c771_ct_absdiff_satsub_u64: random=10000/10000, edges=36/36 PASS` |
| `challenges/c772_ecdsa_ladderleak_hnp_lll.py` | `[OK] c772_ecdsa_ladderleak_hnp_lll: recovered=2/2, unbiased_ctrl=0/2` |
| `challenges/c773_lucky13_mte_block_oracle.py` | `[OK] c773_lucky13_mte_block_oracle: distinguished=10/10, etm_ctrl=0/10` |
| `challenges/c774_minerva_cve_2019_1547.py` | `[OK] c774_minerva_cve_2019_1547: recovered=2/2, fixed_len_ctrl=0/2` |
| `challenges/c775_hqc_syndrome_timing_oracle.py` | `[OK] c775_hqc_syndrome_timing_oracle: dist_early_exit=20/20, ct_decoder_ctrl=0/20` |
| `challenges/c776_ct_sct_unpinned_log_forgery.py` | `[OK] c776_ct_sct_unpinned_log_forgery: forged_unpinned=20/20, pinned_log_ctrl=0/20` |
| `challenges/c777_ct_barrett_kyber_mod_reduce.py` | `[OK] c777_ct_barrett_kyber_mod_reduce: verified 32769/32769 exact Barrett reductions mod 3329 via C++20 CT kernel PASS` |
| `challenges/c778_ct_secure_zeroize_dead_store.py` | `[OK] c778_ct_secure_zeroize_dead_store: verified compiler-safe C++20 zeroization across 9 buffer sizes PASS` |
| `challenges/c779_ct_select_u64_cmov_mask.py` | `[OK] c779_ct_select_u64_cmov_mask: verified c_ct_ge_u64 & c_ct_clamp_u64 across 64-bit edges + 5000 random triples PASS` |
| `challenges/c780_ct_poly_ntt_butterfly_kyber.py` | `[OK] c780_ct_poly_ntt_butterfly_kyber: verified 10000/10000 branchless C++20 NTT butterflies mod 3329 PASS` |
| `challenges/c781_ct_dilithium_mod_reduce.py` | `[OK] c781_ct_dilithium_mod_reduce: verified 20013 exact Dilithium reductions mod 8380417 via C++20 CT kernel PASS` |
| `challenges/c782_ct_gf256_aes_mul.py` | `[OK] c782_ct_gf256_aes_mul: exhaustively verified all 65536/65536 GF(2^8) pairs via table-free C++20 CT kernel PASS` |
| `challenges/c783_ct_chacha20_quarter_round.py` | `[OK] c783_ct_chacha20_quarter_round: verified RFC 8439 vector + 5000/5000 random ARX quarter-rounds via C++20 CT kernel PASS` |
| `challenges/c784_ct_x25519_scalar_clamp.py` | `[OK] c784_ct_x25519_scalar_clamp: verified 5000/5000 RFC 7748 branchless scalar clampings via C++20 CT kernel PASS` |
| `challenges/c785_ct_cmov_bytes_mask.py` | `[OK] c785_ct_cmov_bytes_mask: verified 1000/1000 masked C++20 CT byte-array conditional copies PASS` |
| `challenges/c786_ct_parity_u64_branchless.py` | `[OK] c786_ct_parity_u64_branchless: verified 10009 branchless C++20 64-bit parities PASS` |
| `challenges/c787_ct_abs_i64_branchless.py` | `[OK] c787_ct_abs_i64_branchless: verified 10009 branchless C++20 signed abs_i64 values PASS` |
| `challenges/c788_ct_sha256_round_step.py` | `[OK] c788_ct_sha256_round_step: verified 5000/5000 branchless C++20 SHA-256 round steps PASS` |
| `challenges/c789_ct_keccak_chi_row.py` | `[OK] c789_ct_keccak_chi_row: verified 10000/10000 branchless C++20 Keccak Chi 320-bit rows PASS` |
| `challenges/c790_ct_bitrev_bswap64.py` | `[OK] c790_ct_bitrev_bswap64: verified 10006 branchless C++20 64-bit bit-reversals & involutions PASS` |
| `challenges/c791_ct_cneg_mod64.py` | `[OK] c791_ct_cneg_mod64: verified 10010 branchless C++20 conditional modular negations PASS` |
| `challenges/c792_hmac_truncated_1byte_timing_oracle.py` | `[OK] c792_hmac_truncated_1byte_timing_oracle: forged 8-bit MAC in 102/256 queries; 128-bit MAC rejects PASS` |
| `challenges/c793_tpm_fail_ecdsa_timing_leak.py` | `[OK] c793_tpm_fail_ecdsa_timing_leak: variable loop leaked 9 leading-zero bits, fixed 256-step ladder leaks 0 PASS` |
| `challenges/c794_kyber_slash_division_timing_oracle.py` | `[OK] c794_kyber_slash_division_timing_oracle: exposed=5/5, ct_barrett_ctrl=0/5 PASS` |
| `challenges/c795_rsa_marvin_pkcs1_v15_timing_oracle.py` | `[OK] c795_rsa_marvin_pkcs1_v15_timing_oracle: verified attack/invariant and mitigation PASS` |
| `challenges/c796_ct_gossip_split_view_sth_equivocation.py` | `[OK] c796_ct_gossip_split_view_sth_equivocation: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c797_wpa3_dragonblood_timing_sidechannel.py` | `[OK] c551_wpa3_dragonblood_timing_cache_sidechannel: var_leaks=5/5, ct_swu_ctrl=0/5 PASS` |
| `challenges/c798_hw_aes_cache_evict_reload_t_table.py` | `[OK] c798_hw_aes_cache_evict_reload_t_table: cache_leaks=5/5, ct_simd_ctrl=0/5 PASS` |
| `challenges/c799_hw_hertzbleed_dvfs_frequency_throttling_leak.py` | `[OK] c799_hw_hertzbleed_dvfs_frequency_throttling_leak: DVFS leaked HW via timing (t_low=2509.4ns vs t_high=2841.0ns); dual-rail constant HW=32 mitigates PASS` |
| `challenges/c800_ct_aes_ni_vs_table_timing_invariant.py` | `[OK] c800_ct_aes_ni_vs_table_timing_invariant: C++20 CT GF(2^8) mul matched FIPS-197 vectors PASS` |
| `challenges/c801_falcon_gaussian_sampler_timing.py` | `[OK] C801 Falcon 72-bit RCDT: 2038 probes matched, early-exit 1..18 step leak vs 18-step CT scan PASS` |
| `challenges/c802_aes_t_table_cache_leak_attack.py` | `[OK] C802: OK` |
| `challenges/c803_falcon_rejection_timing_leak_attack.py` | `[OK] C803: OK` |
| `challenges/c804_wpa3_dragonblood_timing_leak_attack.py` | `[OK] C804: OK` |
| `challenges/c805_rsa_blinding_omission_timing_attack.py` | `[OK] C805: OK` |
| `challenges/c806_kocher_timing.py` | `[OK] C27 Kocher Timing (521-bit modexp): hw=1=643 ns vs hw=16=18927 ns (|t_vuln|=114.77, ratio=29.45x), 13/16 bits recovered, ct_kernel_|t|=1.19` |
| `challenges/c807_hmac_timing.py` | `[OK] C43 HMAC Timing Side-Channel: naive_eq |t|=720.59 (ratio=4.63x), compare_digest_ctrl |t|=0.24 (ratio=1.00x) PASS (48.3 ms)` |
| `challenges/c808_ct_memcmp.py` | `[OK] C61 Constant-Time C++20 memcmp (seed=deterministic): exact=PASS, ct_|t|=1.13 (ratio=1.00x), leaky_ctrl_|t|=127.05 (ratio=3.75x) PASS (11.8 ms)` |
| `challenges/c809_elgamal_cca_blinding_oracle.py` | `[OK] c809_elgamal_cca_blinding_oracle: recovered=20/20, kem_dem_ctrl=0/20` |
| `challenges/c810_ecdsa_minerva_bitlength_timing_hnp.py` | `[OK] c810_ecdsa_minerva_bitlength_timing_hnp: recovered=5/5, ct_ladder_ctrl=0/5 PASS` |
| `challenges/c811_ascad_pca.py` | `[OK] C11 ASCAD 1st-Order CPA (2000 traces, byte=2): key_rank=97/256` |
| `challenges/c811_ascad_pca.py` | `[OK] C11 ASCAD PCA-Template (50x2000 subsets): median_rank=186.0/256, shuffled_ctrl=144.5/256` |
| `challenges/c812_smartcard_emv_pin_verify_mitm_bypass.py` | `[OK] c812_smartcard_emv_pin_verify_mitm_bypass: unauth=5/5, arqc_ctrl=0/5 PASS` |
| `challenges/c813_hw_tee_cipherleaks_deterministic_aes_xts_leak.py` | `[OK] c813_hw_tee_cipherleaks_deterministic_aes_xts_leak: deterministic GPA encryption leaked plaintext equality (c1==c2!=c3); per-write randomized tweak hides PASS` |
| `challenges/c814_hsm_zeroize_tamper_mesh_key_destruction.py` | `[OK] c814_hsm_zeroize_tamper_mesh_key_destruction: C++20 c_ct_secure_zeroize wiped 64-byte CSP to all-zero PASS` |
| `challenges/c815_opaque_pake_unmasked_oprf_offline_dict.py` | `[OK] c815_opaque_pake_unmasked_oprf_offline_dict: unblinded OPRF leaked equality & cracked pw, blinded OPRF fix unlinkable PASS` |
| `challenges/c816_crt_fault.py` | `[OK] C9 Bellcore CRT Fault (2048-bit): recovered=1000/1000, guarded_ctrl=0/1000 (12073.2 ms)` |
| `challenges/c817_crt_fault_native_guard.py` | `[OK] C53 Native C++20 CRT Fault Guard + OMP Batch: valid=100/100, fault_leaks=0/100, omp_1k=PASS (9.7 ms)` |
| `challenges/c818_crt_fault_vs_native.py` | `[OK] C86 RSA-CRT Fault vs Native Guard: unguarded=100/100 factored, guarded_leaks=0/100 PASS (0.6 ms)` |
| `challenges/c819_rsa_crt_fault_unknown_msg.py` | `[OK] c819_rsa_crt_fault_unknown_msg: factored=10/10, verify_before_release_ctrl=0/10` |
| `challenges/c820_rsa_pss_zero_salt_fault.py` | `[OK] c820_rsa_pss_zero_salt_fault: factored_zero_salt=10/10, rand_salt_ctrl=0/10` |
| `challenges/c821_psi_ecdh_malicious_client_set_probing.py` | `[OK] c821_psi_ecdh_malicious_client_set_probing: static k_S leaked 2/2 private items, ephemeral per-session k_S fix leaked 0/2 PASS` |
| `challenges/c822_bellcore_single_bit_fault_factors_rsa.py` | `[OK] c822_bellcore_single_bit_fault_factors_rsa: 1-bit RAM fault in sq factored 512-bit RSA N in 1 GCD, verify-before-release fix blocks PASS` |
| `challenges/c823_hw_aes_dfa_piret_quisquater_last_round_fault.py` | `[OK] c823_hw_aes_dfa_piret_quisquater_last_round_fault: 2 faults narrowed 256 key bytes to unique k=0xa7; redundant-compute guard detects PASS` |
| `challenges/c824_hw_ed25519_deterministic_nonce_fault_recovery.py` | `[OK] c824_hw_ed25519_deterministic_nonce_fault_recovery: single fault on h recovered exact Ed25519 scalar a=77712345; verify-after-sign blocks PASS` |
| `challenges/c825_hw_masked_b2a_glitch_probing_leak.py` | `[OK] c825_hw_masked_b2a_glitch_probing_leak: combinational glitch leaked secret 100/100; registered DOM barrier leaked 0/100 PASS` |
| `challenges/c826_hw_second_order_cpa_masked_aes_sbox.py` | `[OK] c826_hw_second_order_cpa_masked_aes_sbox: 1st-order CPA failed (r=0.023), 2nd-order CPA recovered k=0x5a (r=0.368) PASS` |
| `challenges/c827_aes_masked_glitch_cpa.py` | `[OK] C713 Masked AES Glitch+CPA: glitched_recovered=5/5, dual_rail_guarded=0/5 PASS` |
| `challenges/c828_slh_dsa_wots_fault.py` | `[OK] C717 SLH-DSA WOTS+ Fault Grafting: forged=5/5, guarded_single_sig_ctrl=0/5 PASS` |
| `challenges/c829_dpa_second_order_mask_leak.py` | `[OK] C744 2nd-Order Centered-Product CPA: 2share_recovered=5/5, 3share_ctrl=0/5 PASS` |
| `challenges/c830_hw_clock_glitch_dual_rail_guard.py` | `[OK] C830 Hardware Clock-Glitch Dual-Rail Counter Guard: verified PASS` |
| `challenges/c831_hw_laser_fi_redundant_verify_guard.py` | `[OK] C831 Hardware Laser FI Redundant-Execution Guard: verified PASS` |
| `challenges/c832_rowhammer_rsa_crt_fault_guard.py` | `[OK] C832: OK` |
| `challenges/c833_voltage_glitch_gcm_tag_attack.py` | `[OK] C833: OK` |
| `challenges/c834_emfi_aes_rcon_round9_key_recovery_attack.py` | `[OK] C834: OK` |
| `challenges/c835_jtag_swd_fuse_glitch_unlock.py` | `[OK] C835: OK` |
| `challenges/c836_rfc6979_glitch_fault.py` | `[OK] c836_rfc6979_glitch_fault: recovered=20/20, hedged_ctrl=0/20` |
| `challenges/c837_rsa_crt_laser_fault_verify.py` | `[OK] C742 RSA-2048 CRT Bellcore Fault (RFC 7517 KAT + 5/5 2048-bit seeds): factored=5/5, guarded=0/5 PASS` |
| `challenges/c838_chain_enterprise_sso_identity_takeover.py` | `[OK] c838_chain_enterprise_sso_identity_takeover: 4-stage chain (C630->C711->C999->C628) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c839_chain_pki_tls_downgrade_replay.py` | `[OK] c839_chain_pki_tls_downgrade_replay: 3-stage chain (C612->C224->C532) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c840_chain_silicon_to_hsm_key_extraction.py` | `[OK] c840_chain_silicon_to_hsm_key_extraction: 3-stage chain (C618->C824->C615) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c841_chain_zk_rollup_l2_bridge_drain.py` | `[OK] c841_chain_zk_rollup_l2_bridge_drain: 4-stage chain (C601->C202->C597->C560) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c842_chain_threshold_custody_wallet_drain.py` | `[OK] c842_chain_threshold_custody_wallet_drain: 3-stage chain (C621->C652->C611) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c843_chain_e2ee_group_messaging_silent_wiretap.py` | `[OK] c843_chain_e2ee_group_messaging_silent_wiretap: 3-stage chain (C627->C710->C449) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c844_chain_kleptographic_rng_pqc_compromise.py` | `[OK] c844_chain_kleptographic_rng_pqc_compromise: 3-stage chain (C614->C516->C606) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c845_chain_encrypted_mail_storage_exfiltration.py` | `[OK] c845_chain_encrypted_mail_storage_exfiltration: 3-stage chain (C613->C189->C515) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c846_chain_classic_rsa_key_recovery_forgery.py` | `[OK] c846_chain_classic_rsa_key_recovery_forgery: 4-stage chain (C14->C816->C287->C18) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c847_chain_classic_ecdsa_nonce_to_wallet.py` | `[OK] c847_chain_classic_ecdsa_nonce_to_wallet: 3-stage chain (C21/C418->C415->C36) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c848_chain_classic_aead_mac_collapse.py` | `[OK] c848_chain_classic_aead_mac_collapse: 4-stage chain (C22->C215->C14->C43) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c849_chain_classic_dh_subgroup_ssh_hijack.py` | `[OK] c849_chain_classic_dh_subgroup_ssh_hijack: 3-stage chain (C15->C419/C417->C280) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c850_chain_classic_lattice_coppersmith_exposure.py` | `[OK] c850_chain_classic_lattice_coppersmith_exposure: 3-stage chain (C4->C319->C30) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c851_chain_classic_sidechannel_to_ecdsa_key.py` | `[OK] c851_chain_classic_sidechannel_to_ecdsa_key: 3-stage chain (C27->C811->C284) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c852_chain_web_jwt_cose_kerberos_escalation.py` | `[OK] c852_chain_web_jwt_cose_kerberos_escalation: 4-stage chain (C440->C991->C27->C511) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c853_chain_aead_stream_compression_oracle.py` | `[OK] c853_chain_aead_stream_compression_oracle: 4-stage chain (C319->C194->C704->C533) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c854_chain_supply_chain_sigstore_tuf_takeover.py` | `[OK] c854_chain_supply_chain_sigstore_tuf_takeover: 3-stage chain (C540->C1057->C542) succeeded unpatched; fixing any stage 1..3 breaks chain PASS` |
| `challenges/c855_chain_wireless_ble_wpa_emv_downgrade.py` | `[OK] c855_chain_wireless_ble_wpa_emv_downgrade: 4-stage chain (C548->C663->C797->C552) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c856_chain_web3_ecrecover_permit_groth16_exploit.py` | `[OK] c856_chain_web3_ecrecover_permit_groth16_exploit: 4-stage chain (C559->C873->C545->C570) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c857_chain_ai_dp_mpc_beacon_manipulation.py` | `[OK] c857_chain_ai_dp_mpc_beacon_manipulation: 4-stage chain (C579->C31->C1009->C594) succeeded unpatched; fixing any stage 1..4 breaks chain PASS` |
| `challenges/c858_suite_pca_telemetry.py` | `[OK] C77 Suite-Wide PCA (1071 rows): PC1=0.314, PC1+PC2=0.506, shuf_ctrl_PC1=0.184+/-0.005 PASS (26.7 ms)` |
| `challenges/c859_sig_size_speed_bench.py` | `[OK] c859_sig_size_speed_bench: RSA1024=128B (3.54ms/50v), P256=72B (3.07ms/50v), Ed25519=64B (8.07ms/50v)` |
| `challenges/c860_milestone_integrity.py` | `[OK] c860_milestone_integrity: challenge_files=1060 (py=1057, sage=3), missing_docstrings=0, missing_runner=0, version_sync=True (12.0.0), results_rows=1071, fails=0, skips=6 PASS` |
| `challenges/c861_bicentennial_milestone_gate.py` | `[OK] c861_bicentennial_milestone_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c862_quarter_millennium_milestone_gate.py` | `[OK] c862_quarter_millennium_milestone_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c863_tricentennial_milestone_gate.py` | `[OK] c863_tricentennial_milestone_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c864_milestone_integrity_gate.py` | `[OK] c864_milestone_integrity_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c865_quadricentennial_milestone_gate.py` | `[OK] c865_quadricentennial_milestone_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c866_quincentennial_milestone_gate.py` | `[OK] c866_quincentennial_milestone_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c867_milestone_integrity_gate.py` | `[OK] c867_milestone_integrity_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c868_sexcentennial_milestone_gate.py` | `[OK] c868_sexcentennial_milestone_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c869_septingentennial_milestone_gate.py` | `[OK] c869_septingentennial_milestone_gate: files=1060 (py=1057, sage=3), version_sync=12.0.0, results_rows=1071, fails=0 PASS` |
| `challenges/c870_octingentennial_milestone_gate.py` | `[OK] c870_octingentennial_milestone_gate: files=1060 (py=1057, sage=3, results_rows=1071) PASS` |
| `challenges/c871_x509_null_byte_cn_spoofing_moxie.py` | `[OK] c871_x509_null_byte_cn_spoofing_moxie: verified attack/invariant and mitigation PASS` |
| `challenges/c872_ethereum_ecrecover_zero_address_bypass.py` | `[OK] c872_ethereum_ecrecover_zero_address_bypass: Ethereum `ecrecover` Returning `0x0` Address Bypass verified PASS` |
| `challenges/c873_erc2612_permit_missing_nonce_replay.py` | `[OK] c873_erc2612_permit_missing_nonce_replay: ERC-2612 `permit()` Missing Nonce Increment Replay verified PASS` |
| `challenges/c874_acme_http01_domain_validation_hijack.py` | `[OK] c874_acme_http01_domain_validation_hijack: 1/4 BGP-hijacked vantage bypassed single-CA check; MPIC quorum=3 rejects PASS` |
| `challenges/c875_dnssec_nsec3_zone_walking_offline_crack.py` | `[OK] c875_dnssec_nsec3_zone_walking_offline_crack: cracked NSEC3 owner offline from dictionary; keyed NSEC5 prevents PASS` |
| `challenges/c876_ocsp_stapling_must_staple_soft_fail.py` | `[OK] c876_ocsp_stapling_must_staple_soft_fail: dropped OCSP bypassed soft-fail; Must-Staple hard-fails PASS` |
| `challenges/c877_tpm2_pcr_extend_order_sensitivity.py` | `[OK] c877_tpm2_pcr_extend_order_sensitivity: verified TPM 2.0 PCR_Extend non-commutativity (AB != BA) PASS` |
| `challenges/c878_fido2_signcount_cloned_authenticator_detect.py` | `[OK] c878_fido2_signcount_cloned_authenticator_detect: rejected non-increasing signCount (42<=42, 17<=42); accepted 43>42 PASS` |
| `challenges/c879_mcp_agent_token_replay.py` | `[OK] C879 MCP Agent Token Replay: cross-audience & replayed jti rejected PASS` |
| `challenges/c880_c2pa_provenance_manifest_strip.py` | `[OK] C880 C2PA Hard-Binding: stripped manifest & tampered asset rejected PASS` |
| `challenges/c881_spectre_v1_secret_branch.py` | `[OK] C881 Spectre-v1 Guard: branchless index masking PASS` |
| `challenges/c882_portsmash_cache_bank_conflict.py` | `[OK] C882 PortSmash/Cache-Bank: full-table CT scan PASS` |
| `challenges/c883_oidc_at_hash_omission.py` | `[OK] C883 OIDC at_hash (OIDC Core A.1 KAT + substitution/omission rejection): PASS` |
| `challenges/c884_sigstore_rekor_timestamp_bypass.py` | `[OK] C884 Sigstore Rekor Time: expired cert signing time rejected PASS` |
| `challenges/c885_tuf_freeze_mix_and_match.py` | `[OK] C885 TUF Freeze/Rollback: stale & rolled-back metadata rejected PASS` |
| `challenges/c886_mcp_a2a_capability_escalation.py` | `[OK] C886 MCP/A2A Capability Guard: cross-agent escalation blocked PASS` |
| `challenges/c887_privacypass_unlinkability_guard.py` | `[OK] C887 Privacy Pass Unlinkability Guard: verified PASS` |
| `challenges/c888_ohttp_encap_replay_guard.py` | `[OK] C888 OHTTP Encapsulated-Key Replay Guard: verified PASS` |
| `challenges/c889_zkml_quantization_wraparound_guard.py` | `[OK] C889 zkML Quantization Wraparound Guard: verified PASS` |
| `challenges/c890_cross_chain_bridge_finality_guard.py` | `[OK] C890 Cross-Chain Bridge Finality & Domain Guard: verified PASS` |
| `challenges/c891_passkey_attestation_ca_pinning_guard.py` | `[OK] C891 Passkey FIDO2 MDS Attestation Policy Guard: verified PASS` |
| `challenges/c892_agentic_tool_delegation_attenuation_guard.py` | `[OK] C892 Agentic MCP/A2A Capability Attenuation Guard: verified PASS` |
| `challenges/c893_sev_snp_tdx_attestation_nonce_guard.py` | `[OK] C893 SEV-SNP/TDX Attestation Nonce Freshness Guard: verified PASS` |
| `challenges/c894_tpm2_quote_replay_nonce_guard.py` | `[OK] C894 TPM 2.0 Quote Nonce & PCR Binding Guard: verified PASS` |
| `challenges/c895_tee_model_weight_integrity_guard.py` | `[OK] C895 Confidential AI TEE Model-Weight Integrity Guard: verified PASS` |
| `challenges/c896_openid4vp_nonce_aud_guard.py` | `[OK] C896 OpenID4VP Nonce & Audience Replay Guard: verified PASS` |
| `challenges/c897_arm_cca_realm_token_guard.py` | `[OK] C897 Arm CCA Realm Attestation Guard: verified PASS` |
| `challenges/c898_cxl3_ide_iv_monotonic_guard.py` | `[OK] C898 CXL 3.0 IDE IV-Monotonicity Guard: verified PASS` |
| `challenges/c899_webauthn_prf_extension_domain_guard.py` | `[OK] C899 WebAuthn PRF Extension Domain-Separation Guard: verified PASS` |
| `challenges/c900_oidc_backchannel_logout_jti_guard.py` | `[OK] C900 OIDC Back-Channel Logout Guard: verified PASS` |
| `challenges/c901_cosign_bundle_rekor_set_guard.py` | `[OK] C901 Cosign Bundle Rekor SET & Inclusion Guard: verified PASS` |
| `challenges/c902_kms_envelope_key_version_pin_guard.py` | `[OK] C902 Cloud KMS Envelope Key-Version & Context Guard: verified PASS` |
| `challenges/c903_intel_tdx_mrtd_rtmr_guard.py` | `[OK] C903 Intel TDX MRTD/RTMR Measurement Pinning Guard: verified PASS` |
| `challenges/c904_riscv_pmp_enclave_isolation_guard.py` | `[OK] C904 RISC-V PMP Enclave Memory Isolation Guard: verified PASS` |
| `challenges/c905_pcie6_flit_ide_replay_guard.py` | `[OK] C905 PCIe 6.0 Flit-Mode IDE Anti-Replay Guard: verified PASS` |
| `challenges/c906_zkml_onnx_op_completeness_guard.py` | `[OK] C906 zkML ONNX Operator Completeness Guard: verified PASS` |
| `challenges/c907_dpsgd_renyi_budget_accountant_guard.py` | `[OK] C907 DP-SGD RDP Privacy-Budget Accountant Guard: verified PASS` |
| `challenges/c908_fl_secagg_dropout_mask_guard.py` | `[OK] C908 FL Secure-Aggregation Dropout Threshold Guard: verified PASS` |
| `challenges/c909_intent_fill_proof_replay_guard.py` | `[OK] C909 Cross-Chain Intent Fill-Proof Replay Guard: verified PASS` |
| `challenges/c910_downfall_gds_avx_gather_guard.py` | `[OK] C910 Downfall/GDS AVX-Gather Mitigation Guard: verified PASS` |
| `challenges/c911_spectre_v2_retbleed_ibpb_guard.py` | `[OK] C911 Spectre-v2/Retbleed IBPB & eIBRS Guard: verified PASS` |
| `challenges/c912_zenbleed_inception_ret_guard.py` | `[OK] C912 Zenbleed/Inception RSB & SRSO Guard: verified PASS` |
| `challenges/c913_spiffe_spire_svid_domain_guard.py` | `[OK] C913 SPIFFE/SPIRE SVID Trust-Domain Pinning Guard: verified PASS` |
| `challenges/c914_slsa_v1_provenance_builder_guard.py` | `[OK] C914 SLSA v1.0 Provenance Builder & Digest Guard: verified PASS` |
| `challenges/c915_aws_nitro_enclave_pcr_guard.py` | `[OK] C915 AWS Nitro Enclave PCR0/PCR8 Guard: verified PASS` |
| `challenges/c916_fido2_cross_origin_iframe_guard.py` | `[OK] C916 FIDO2 Cross-Origin Iframe & Origin Guard: verified PASS` |
| `challenges/c917_sealed_sender_cert_expiry_guard.py` | `[OK] C917 Signal Sealed-Sender Cert Expiry Guard: verified PASS` |
| `challenges/c918_confidential_space_oidc_hwmodel_guard.py` | `[OK] C918 Confidential Space OIDC hwmodel/swname Guard: verified PASS` |
| `challenges/c919_tpm2_nv_monotonic_counter_guard.py` | `[OK] C919 TPM 2.0 NV Monotonic Counter Guard: verified PASS` |
| `challenges/c920_agentic_mcp_tool_schema_pin_guard.py` | `[OK] C920 Agentic MCP Tool-Schema Pinning Guard: verified PASS` |
| `challenges/c921_l1_to_l2_message_nonce_guard.py` | `[OK] C921 L1-to-L2 Message-Nonce Monotonicity Guard: verified PASS` |
| `challenges/c922_fulcio_oidc_issuer_subject_guard.py` | `[OK] C922 Fulcio OIDC Issuer & SAN Pinning Guard: verified PASS` |
| `challenges/c923_cosign_keyless_rekor_bundle_guard.py` | `[OK] C923 Cosign Keyless Bundle Verification Guard: verified PASS` |
| `challenges/c924_sev_snp_policy_debug_vmpl_guard.py` | `[OK] C924 AMD SEV-SNP POLICY.DEBUG & VMPL Guard: verified PASS` |
| `challenges/c925_sgx_mrsigner_isvsvn_guard.py` | `[OK] C925 Intel SGX MRSIGNER & ISVSVN Guard: verified PASS` |
| `challenges/c926_puf_helper_data_mac_guard.py` | `[OK] C926 Hardware PUF Helper-Data MAC Guard: verified PASS` |
| `challenges/c927_http_msg_sig_rfc9421_guard.py` | `[OK] C927 HTTP Message Signatures RFC 9421 Component Guard: verified PASS` |
| `challenges/c928_oauth21_par_request_uri_guard.py` | `[OK] C928 OAuth 2.1 PAR request_uri Single-Use Guard: verified PASS` |
| `challenges/c929_acme_key_authorization_guard.py` | `[OK] C929 ACME keyAuthorization Binding Guard: verified PASS` |
| `challenges/c930_sigstore_sbom_digest_pin_guard.py` | `[OK] C930 Sigstore SBOM Digest-Pinning Guard: verified PASS` |
| `challenges/c931_tuf_delegation_path_glob_guard.py` | `[OK] C931 TUF Delegation Path & Threshold Guard: verified PASS` |
| `challenges/c932_eip712_verifying_contract_guard.py` | `[OK] C932 EIP-712 verifyingContract Binding Guard: verified PASS` |
| `challenges/c933_federated_learning_krum_byzantine_guard.py` | `[OK] C933 Federated Learning Byzantine Median Guard: verified PASS` |
| `challenges/c934_sgx_epid_dcap_tcb_status_guard.py` | `[OK] C934 Intel SGX DCAP TCB_STATUS Guard: verified PASS` |
| `challenges/c935_sev_snp_guest_vmsa_digest_guard.py` | `[OK] C935 AMD SEV-SNP Launch-Digest Guard: verified PASS` |
| `challenges/c936_evm_precompile_oog_silent_fail.py` | `[OK] C936: OK` |
| `challenges/c937_mcp_tool_poisoning_rug_pull.py` | `[OK] C937: OK` |
| `challenges/c938_model_weight_pickle_rce.py` | `[OK] C938: OK` |
| `challenges/c939_spectre_rsb_underflow.py` | `[OK] C939: OK` |
| `challenges/c940_cors_null_origin_credentials_leak.py` | `[OK] C940: OK` |
| `challenges/c941_gha_pull_request_target_artifact.py` | `[OK] C941: OK` |
| `challenges/c942_x509_name_constraints_sct_bypass.py` | `[OK] C942: OK` |
| `challenges/c943_postmessage_origin_wildcard.py` | `[OK] C943: OK` |
| `challenges/c944_seccomp_toctou_pointer_race.py` | `[OK] C944: OK` |
| `challenges/c945_container_cgroup_release_agent_escape.py` | `[OK] C945: OK` |
| `challenges/c946_hls_ext_x_key_ssrf.py` | `[OK] C946: OK` |
| `challenges/c947_polyglot_png_zip_confusion.py` | `[OK] C947: OK` |
| `challenges/c948_trojan_source_bidi_override.py` | `[OK] C948: OK` |
| `challenges/c949_http2_continuation_flood.py` | `[OK] C949: OK` |
| `challenges/c950_pte_bitflip_smep_smap.py` | `[OK] C950: OK` |
| `challenges/c951_zip_slip_symlink_escape.py` | `[OK] C951: OK` |
| `challenges/c952_dns_rebinding_ttl0_ssrf.py` | `[OK] C952: OK` |
| `challenges/c953_tcp_offpath_blind_rst_injection.py` | `[OK] C953: OK` |
| `challenges/c954_thunderbolt_preboot_dma_evil_maid.py` | `[OK] C954: OK` |
| `challenges/c955_stlf_4k_aliasing_stall.py` | `[OK] C955: OK` |
| `challenges/c956_riscv_mstatus_mprv_privilege_escalation.py` | `[OK] C956: OK` |
| `challenges/c957_pcie_acs_p2p_iommu_bypass.py` | `[OK] C957: OK` |
| `challenges/c958_http_cl_te_request_smuggling.py` | `[OK] C958: OK` |
| `challenges/c959_ssrf_ipv6_mapped_loopback_bypass.py` | `[OK] C959: OK` |
| `challenges/c960_evm_create2_metamorphic_swap.py` | `[OK] C960: OK` |
| `challenges/c961_int_min_abs_signedness_overflow.py` | `[OK] C961: OK` |
| `challenges/c962_yaml_python_object_deser_rce.py` | `[OK] C962: OK` |
| `challenges/c963_unicode_nfkc_kelvin_auth_bypass.py` | `[OK] C963: OK` |
| `challenges/c964_avx512_frequency_throttling_leak.py` | `[OK] C964: OK` |
| `challenges/c965_portsmash_btb_smt_contention.py` | `[OK] C965: OK` |
| `challenges/c966_stride_prefetcher_secret_leak.py` | `[OK] C966: OK` |
| `challenges/c967_tpm2_s3_sleep_pcr_reset.py` | `[OK] C967: OK` |
| `challenges/c968_http2_h2c_cleartext_smuggling.py` | `[OK] C968: OK` |
| `challenges/c969_websocket_cswsh_origin_bypass.py` | `[OK] C969: OK` |
| `challenges/c970_tomcat_semicolon_path_norm_bypass.py` | `[OK] C970: OK` |
| `challenges/c971_evm_tx_origin_phishing.py` | `[OK] C971: OK` |
| `challenges/c972_npm_postinstall_build_hook_rce.py` | `[OK] C972: OK` |
| `challenges/c973_redos_catastrophic_backtracking.py` | `[OK] C973: OK` |
| `challenges/c974_tmp_symlink_o_creat_race.py` | `[OK] C974: OK` |
| `challenges/c975_spectre_bti_btb_history.py` | `[OK] C975: OK` |
| `challenges/c976_x509_ca_chain_verify.py` | `[OK] c976_x509_ca_chain_verify: valid_leaf=10/10, rogue_ca_accepted=0/10` |
| `challenges/c977_bip32_nonhardened_key_escalation.py` | `[OK] c977_bip32_nonhardened_key_escalation: escalated=20/20, hardened_ctrl=0/20` |
| `challenges/c978_cross_chain_replay_eip155.py` | `[OK] c978_cross_chain_replay_eip155: replayed=20/20, eip155_ctrl=0/20` |
| `challenges/c979_oauth2_pkce_code_interception.py` | `[OK] c979_oauth2_pkce_code_interception: stolen_no_pkce=20/20, pkce_s256_ctrl=0/20` |
| `challenges/c980_enclave_attestation_replay.py` | `[OK] c980_enclave_attestation_replay: replayed=20/20, fresh_nonce_ctrl=0/20` |
| `challenges/c981_jwt_kid_path_traversal.py` | `[OK] c981_jwt_kid_path_traversal: forged_devnull=20/20, allowlist_ctrl=0/20` |
| `challenges/c982_dnssec_nsec_zone_walking.py` | `[OK] c982_dnssec_nsec_zone_walking: walked_nsec=10/10, nsec3_ctrl=0/10` |
| `challenges/c983_jwt_jwk_header_injection.py` | `[OK] c983_jwt_jwk_header_injection: forged_jwk=20/20, pinned_jwks_ctrl=0/20` |
| `challenges/c984_kerberos_asrep_roasting.py` | `[OK] c984_kerberos_asrep_roasting: cracked=20/20, preauth_aes256_ctrl=0/20` |
| `challenges/c985_multisig_duplicate_signer_quorum.py` | `[OK] c985_multisig_duplicate_signer_quorum: bypassed=20/20, unique_quorum_ctrl=0/20` |
| `challenges/c986_merkle_unpinned_root_forgery.py` | `[OK] c986_merkle_unpinned_root_forgery: forged_unpinned=20/20, pinned_root_ctrl=0/20` |
| `challenges/c987_export_key_truncation_bruteforce.py` | `[OK] c987_export_key_truncation_bruteforce: cracked_trunc=10/10, full_128bit_ctrl=0/10` |
| `challenges/c988_webauthn_fido2_missing_rp_id_hash_phishing.py` | `[OK] c988_webauthn_fido2_missing_rp_id_hash_phishing: evil.example assertion accepted without rpIdHash check, strict rpIdHash+UP fix rejects PASS` |
| `challenges/c989_tpm_ek_ak_missing_aik_quote_nonce_replay.py` | `[OK] c989_tpm_ek_ak_missing_aik_quote_nonce_replay: stale TPM2_Quote replayed without nonce check, strict extraData+PCR fix rejects PASS` |
| `challenges/c990_saml_xml_signature_wrapping_xsw.py` | `[OK] c990_saml_xml_signature_wrapping_xsw: XSW prepended admin assertion bypassed doc-order consumer, strict single-ref fix rejects PASS` |
| `challenges/c991_kerberos_asrep_roasting_preauth_disabled.py` | `[OK] c991_kerberos_asrep_roasting_preauth_disabled: unauthenticated AS-REP cracked offline, PA-ENC-TIMESTAMP preauth fix blocks PASS` |
| `challenges/c992_dnssec_nsec_zone_walking.py` | `[OK] c992_dnssec_nsec_zone_walking: NSEC chain enumerated 5/5 private subdomains, salted NSEC3 fix hides all PASS` |
| `challenges/c993_bip32_nonhardened_parent_key_recovery.py` | `[OK] c993_bip32_nonhardened_parent_key_recovery: leaked non-hardened child + xpub recovered exact master k_par, hardened derivation fix blocks PASS` |
| `challenges/c994_acme_http01_missing_key_auth_thumbprint.py` | `[OK] c994_acme_http01_missing_key_auth_thumbprint: omitted JWK thumbprint allowed cross-account ACME hijack, RFC 8555 fix rejects PASS` |
| `challenges/c995_age_stanza_file_key_reuse_cross_file.py` | `[OK] c995_age_stanza_file_key_reuse_cross_file: reused file_key+nonce leaked full chunk-0 plaintext, per-file CSPRNG fix isolates PASS` |
| `challenges/c996_webauthn_signcount_rollback_clone.py` | `[OK] c996_webauthn_signcount_rollback_clone: cloned key with rolled-back signCount accepted without check, monotonic counter fix detects PASS` |
| `challenges/c997_ntlm_relay_missing_mic_channel_binding.py` | `[OK] c997_ntlm_relay_missing_mic_channel_binding: NTLMv2 without CBT relayed across TLS sessions, EPA channel-binding fix blocks PASS` |
| `challenges/c998_zip_crc32_known_plaintext_key_recovery.py` | `[OK] c998_zip_crc32_known_plaintext_key_recovery: inverted 12-byte PKZIP CRC32+LCG state backwards to exact 96-bit initial key PASS` |
| `challenges/c999_jwt_kid_sql_injection_key_confusion.py` | `[OK] c999_jwt_kid_sql_injection_key_confusion: forged HS256 admin JWT via ../../dev/null kid; allowlist rejects PASS` |
| `challenges/c1000_ocsp_stapling_expired_response_replay.py` | `[OK] c1000_ocsp_stapling_expired_response_replay: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c1001_tuf_mix_and_match_snapshot_mismatch.py` | `[OK] c1001_tuf_mix_and_match_snapshot_mismatch: mix=5/5, snapshot_ctrl=0/5 PASS` |
| `challenges/c1002_slsa_provenance_unpinned_builder_id.py` | `[OK] c1002_slsa_provenance_unpinned_builder_id: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c1003_cosign_keyless_missing_oidc_issuer_pin.py` | `[OK] c1003_cosign_keyless_missing_oidc_issuer_pin: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c1004_sgx_enclave_missing_mrenclave_check.py` | `[OK] c1004_sgx_enclave_missing_mrenclave_check: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c1005_amd_sev_snp_missing_tcb_version_check.py` | `[OK] c1005_amd_sev_snp_missing_tcb_version_check: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c1006_wpa2_krack_ptk_nonce_reinstall_zero.py` | `[OK] c552_wpa2_krack_key_reinstallation: resets=5/5, guarded_ctrl=0/5 PASS` |
| `challenges/c1007_zcash_sapling_diversified_base_check.py` | `[OK] c1007_zcash_sapling_diversified_base_check: signed bad claim bypassed sig-only verifier, strict policy+sig fix rejects PASS` |
| `challenges/c1008_eip712_missing_chainid_cross_chain_replay.py` | `[OK] c1008_eip712_missing_chainid_cross_chain_replay: replayed=5/5, chainid_ctrl=0/5 PASS` |
| `challenges/c1009_federated_learning_gradient_inversion_dlg.py` | `[OK] c1009_federated_learning_gradient_inversion_dlg: inverted=5/5, secagg_ctrl=0/5 PASS` |
| `challenges/c1010_spectre_v1_bounds_check_bypass_mask.py` | `[OK] c1010_spectre_v1_bounds_check_bypass_mask: Spectre-v1 Speculative Bounds-Check Bypass vs. Constant-Time Index Masking verified PASS` |
| `challenges/c1011_x509_name_constraints_san_cn_bypass.py` | `[OK] c1011_x509_name_constraints_san_cn_bypass: rogue SAN=bank.example.com bypassed CN-only Name Constraints; RFC 5280 SAN-first check rejects PASS` |
| `challenges/c1012_auth_webauthn_fido2_rpid_origin_confusion.py` | `[OK] c1012_auth_webauthn_fido2_rpid_origin_confusion: phishing-origin assertion bypassed challenge-only verifier; strict rpIdHash+origin+UP check rejects PASS` |
| `challenges/c1013_hw_tee_sgx_sev_attestation_quote_replay.py` | `[OK] c1013_hw_tee_sgx_sev_attestation_quote_replay: captured TEE quote replayed across sessions without nonce check; report_data==SHA256(nonce) rejects PASS` |
| `challenges/c1014_cloud_kms_envelope_confused_deputy_aad.py` | `[OK] c1014_cloud_kms_envelope_confused_deputy_aad: Tenant B decrypted Tenant A ciphertext without EncryptionContext; tenant-bound AAD rejects PASS` |
| `challenges/c1015_auth_saml_xml_signature_wrapping_xsw.py` | `[OK] c1015_auth_saml_xml_signature_wrapping_xsw: prepended unsigned admin assertion escalated in XSW-vulnerable SP; DOM-node-bound verifier returns alice PASS` |
| `challenges/c1016_provenance_c2pa_metadata_stripping_rebinding.py` | `[OK] c1016_provenance_c2pa_metadata_stripping_rebinding: transplanted C2PA manifest bypassed sig-only verifier; hard-binding SHA-256 asset check rejects PASS` |
| `challenges/c1017_webauthn_uv_rpid.py` | `[OK] C1017 WebAuthn (W3C 37B authenticatorData + P-256 ECDSA + UV/rpIdHash guard): PASS` |
| `challenges/c1018_oauth2_dpop_token_binding.py` | `[OK] C1018 OAuth2 DPoP (RFC 9449 Fig.2 ES256 + Sec.6.1 jkt): verified & replay/binding guards PASS` |
| `challenges/c1019_ecc_em_template.py` | `[OK] C741 ECC EM Template (16-class ML, 5 seeds x 200): unblinded=80.3%, blinded_chance=6.0% (expected ~6.2%) PASS` |
| `challenges/c1020_saml_xsw_comment_splitting.py` | `[OK] C1020 SAML CVE-2017-11427 XML Comment-Splitting (minidom firstChild vs ElementTree): PASS` |
| `challenges/c1021_confidential_gpu_pcie_dma_guard.py` | `[OK] C1021 Confidential GPU PCIe DMA Anti-Replay (AES-256-GCM): PASS` |
| `challenges/c1022_confidential_ai_kv_cache_isolation.py` | `[OK] C1022 Confidential AI KV-Cache Tenant Isolation Guard: verified PASS` |
| `challenges/c1023_ethereum_ecrecover_nonzero_guard.py` | `[OK] C1023: OK` |
| `challenges/c1024_erc2612_permit_deadline_nonce_guard.py` | `[OK] C1024: OK` |
| `challenges/c1025_sigstore_tlog_checkpoint_cosig_guard.py` | `[OK] C1025: OK` |
| `challenges/c1026_intel_tdx_tdreport_mrtd_rtmr_guard.py` | `[OK] C1026: OK` |
| `challenges/c1027_riscv_pmp_lock_tor_bypass_guard.py` | `[OK] C1027: OK` |
| `challenges/c1028_optimistic_bridge_challenge_window_guard.py` | `[OK] C1028: OK` |
| `challenges/c1029_ai_agent_capability_token_guard.py` | `[OK] C1029: OK` |
| `challenges/c1030_webauthn_backup_signcount_guard.py` | `[OK] C1030: OK` |
| `challenges/c1031_spectre_v1_bounds_bypass_attack.py` | `[OK] C1031: OK` |
| `challenges/c1032_slsa_materials_substitution_attack.py` | `[OK] C1032: OK` |
| `challenges/c1033_saml_xsw_wrapping_attack.py` | `[OK] C1033: OK` |
| `challenges/c1034_oauth_redirect_open_redirect_attack.py` | `[OK] C1034: OK` |
| `challenges/c1035_pcie_ide_replay_rollback_attack.py` | `[OK] C1035: OK` |
| `challenges/c1036_sev_tdx_host_rollback_attack.py` | `[OK] C1036: OK` |
| `challenges/c1037_arm_cca_realm_token_substitution_attack.py` | `[OK] C1037: OK` |
| `challenges/c1038_rag_indirect_prompt_injection_attack.py` | `[OK] C1038: OK` |
| `challenges/c1039_oidc_id_token_nonce_omission_attack.py` | `[OK] C1039: OK` |
| `challenges/c1040_webauthn_rpid_hash_subdomain_attack.py` | `[OK] C1040: OK` |
| `challenges/c1041_imdsv1_ssrf_token_exfil_attack.py` | `[OK] C1041: OK` |
| `challenges/c1042_dnssec_ds_chain_stripping_attack.py` | `[OK] C1042: OK` |
| `challenges/c1043_deterministic_db_frequency_leak_attack.py` | `[OK] C1043: OK` |
| `challenges/c1044_dependency_confusion_registry_attack.py` | `[OK] C1044: OK` |
| `challenges/c1045_mutable_git_tag_hijack_attack.py` | `[OK] C1045: OK` |
| `challenges/c1046_c2pa_hard_binding_hash_mismatch_attack.py` | `[OK] C1046: OK` |
| `challenges/c1047_ntp_clock_stepback_replay_attack.py` | `[OK] C1047: OK` |
| `challenges/c1048_cold_boot_dram_remanence_attack.py` | `[OK] C1048: OK` |
| `challenges/c1049_oauth2_dpop_ath_omission_attack.py` | `[OK] C1049: OK` |
| `challenges/c1050_spi_flash_xip_toctou_swap_attack.py` | `[OK] C1050: OK` |
| `challenges/c1051_webauthn_rpid_relay.py` | `[OK] c1051_webauthn_rpid_relay: relayed_buggy=20/20, strict_rpid_ctrl=0/20` |
| `challenges/c1052_merkle_leaf_node_confusion.py` | `[OK] c1052_merkle_leaf_node_confusion: forged_raw=20/20, rfc6962_ctrl=0/20` |
| `challenges/c1053_saml_xsw_signature_wrapping.py` | `[OK] c1053_saml_xsw_signature_wrapping: escalated_buggy=20/20, strict_ref_ctrl=0/20` |
| `challenges/c1054_x509_basic_constraints_ca_false.py` | `[OK] c1054_x509_basic_constraints_ca_false: bypassed=20/20, ca_check_ctrl=0/20` |
| `challenges/c1055_jwt_jku_untrusted_jwks_ssrf_forgery.py` | `[OK] c1055_jwt_jku_untrusted_jwks_ssrf_forgery: untrusted=5/5, allowlist_ctrl=0/5 PASS` |
| `challenges/c1056_sigstore_fulcio_rekor_missing_inclusion.py` | `[OK] c540_sigstore_fulcio_rekor_inclusion_bypass: unlogged=5/5, rekor_ctrl=0/5 PASS` |
| `challenges/c1057_tuf_freeze_attack_missing_timestamp_exp.py` | `[OK] c1057_tuf_freeze_attack_missing_timestamp_exp: freeze=5/5, expiry_ctrl=0/5 PASS` |
| `challenges/c1058_lora_adapter_sleeper_backdoor_attack.py` | `[OK] C1058: OK` |
| `challenges/c1059_rowhammer_bitflip_key_fault.py` | `[OK] C1059 Rowhammer Bit-Flip: key-schedule integrity tag rejects flip PASS` |
| `challenges/c1060_mcp_sampling_elicitation_exfil.py` | `[OK] C1060: OK` |
