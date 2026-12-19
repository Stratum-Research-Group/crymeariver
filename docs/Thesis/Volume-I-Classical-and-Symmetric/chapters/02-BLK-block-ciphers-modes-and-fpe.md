# Chapter 2 · `BLK` — Block ciphers, modes, tweakable, and FPE

**Volume I** · chapter 2 of 6 · block `BLK` · `C22`–`C88` · 67 items

Domain as the registry defines it: Block ciphers, modes, tweakable, and FPE.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/SYMMETRIC_AEAD_AND_HASH.md](../../../../docs/SYMMETRIC_AEAD_AND_HASH.md)

Tiers present: easy 4 · medium 32 · hard 23 · advanced 6 · extra 2

Tiers absent: none

Kind: attack 53 · model 14

## easy (4)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C22` | C22 [MODEL]: Differential Privacy Per-Sample Gradient L2-Norm Clipping Guard. | model | [c22_differential_privacy_clip_norm_guard.py](../../../../challenges/c22_differential_privacy_clip_norm_guard.py) |
| `C23` | mXSS parser differential vs canonical DOM + CSP hash guard. | model | [c23_mxss_parser_differential.py](../../../../challenges/c23_mxss_parser_differential.py) |
| `C82` | Camellia 7Round Impossible Differential (NBLK20) | attack | [c82_camellia_7round_impossible_differential.py](../../../../challenges/c82_camellia_7round_impossible_differential.py) |
| `C83` | Blowfish Weak Key Class Detection (NBLK21) | attack | [c83_blowfish_weak_key_class_detection.py](../../../../challenges/c83_blowfish_weak_key_class_detection.py) |

## medium (32)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C24` | AES-CBC Bit-Flipping / Malleability Attack. | attack | [c24_cbc_bitflip.py](../../../../challenges/c24_cbc_bitflip.py) |
| `C25` | AES-ECB IND-CPA Distinguisher (Block-Repetition Leak). | attack | [c25_aes_ecb_distinguisher.py](../../../../challenges/c25_aes_ecb_distinguisher.py) |
| `C26` | AES-CTR Unauthenticated Bit-Flipping Attack (Cryptopals #26) | attack | [c26_aes_ctr_bitflip_privilege.py](../../../../challenges/c26_aes_ctr_bitflip_privilege.py) |
| `C27` | AES-ECB Ciphertext Block-Reordering Forgery | attack | [c27_ecb_block_reordering.py](../../../../challenges/c27_ecb_block_reordering.py) |
| `C28` | AES-CBC Unauthenticated Tail-Truncation Forgery | attack | [c28_cbc_tail_truncation_forgery.py](../../../../challenges/c28_cbc_tail_truncation_forgery.py) |
| `C29` | Reduced-Round (2-Round) XTEA Differential Distinguisher | model | [c29_xtea_reduced_round_diff.py](../../../../challenges/c29_xtea_reduced_round_diff.py) |
| `C30` | Identical-Round-Key Feistel Slide-Attack Distinguisher | attack | [c30_feistel_slide_attack_distinguisher.py](../../../../challenges/c30_feistel_slide_attack_distinguisher.py) |
| `C31` | Reduced-Round (1-Round) Speck32/64 Differential Distinguisher | model | [c31_speck_reduced_round_diff.py](../../../../challenges/c31_speck_reduced_round_diff.py) |
| `C32` | AES-CBC Static-IV Common-Prefix Distinguisher | attack | [c32_aes_cbc_iv_reuse_prefix_leak.py](../../../../challenges/c32_aes_cbc_iv_reuse_prefix_leak.py) |
| `C33` | AES-ECB Known-Block Dictionary Attack on Status Tokens | attack | [c33_aes_ecb_known_block_dictionary.py](../../../../challenges/c33_aes_ecb_known_block_dictionary.py) |
| `C34` | OpenPGP EFAIL (CVE-2017-17688) — CFB Malleability Without MDC Integrity | model | [c34_openpgp_efail_cfb_malleability.py](../../../../challenges/c34_openpgp_efail_cfb_malleability.py) |
| `C35` | AES-128 1-Round Related-Key Cancellation vs. Full 10-Round Key Schedule | model | [c35_aes128_related_key_1r.py](../../../../challenges/c35_aes128_related_key_1r.py) |
| `C36` | AES-CBC Static Zero-IV Multi-Message Prefix Equality Leak | model | [c36_aes_cbc_zero_iv_prefix_leak.py](../../../../challenges/c36_aes_cbc_zero_iv_prefix_leak.py) |
| `C37` | Unauthenticated AES-ECB Session-Cookie Block-Splicing Privilege Escalation | model | [c37_ecb_cookie_block_splicing.py](../../../../challenges/c37_ecb_cookie_block_splicing.py) |
| `C38` | Format-Preserving Encryption (FF1/Feistel) Small-Domain Codebook Attack | model | [c38_format_preserving_ff1_small_domain_cycle.py](../../../../challenges/c38_format_preserving_ff1_small_domain_cycle.py) |
| `C39` | 4-Round AES Impossible Differential Distinguisher | model | [c39_aes_impossible_differential_4round_distinguisher.py](../../../../challenges/c39_aes_impossible_differential_4round_distinguisher.py) |
| `C40` | SSH-CBC Plaintext Recovery via Encrypted Packet-Length Oracle (CPNI-2008) | model | [c40_ssh_cbc_plaintext_recovery_cpni_2008.py](../../../../challenges/c40_ssh_cbc_plaintext_recovery_cpni_2008.py) |
| `C41` | Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov) | attack | [c41_differential_privacy_laplace_float_snap.py](../../../../challenges/c41_differential_privacy_laplace_float_snap.py) |
| `C42` | Simon's Quantum Algorithm on 1-Round Even-Mansour (Exact Period Recovery) | model | [c42_quantum_simon_even_mansour_period_recovery.py](../../../../challenges/c42_quantum_simon_even_mansour_period_recovery.py) |
| `C43` | OpenPGP EFAIL CFB Malleability Exfiltration Gadget | model | [c43_openpgp_efail_cfb_malleability_gadget.py](../../../../challenges/c43_openpgp_efail_cfb_malleability_gadget.py) |
| `C44` | C44 [MODEL]: FAEST MPC-in-the-Head AES-VOLE Consistency Check Verifier. | model | [c44_faest_vole_consistency_guard.py](../../../../challenges/c44_faest_vole_consistency_guard.py) |
| `C45` | AES-CBC IV bit-flipping attack vs authenticated AES-GCM. | attack | [c45_aes_cbc_bit_flipping_iv_attack.py](../../../../challenges/c45_aes_cbc_bit_flipping_iv_attack.py) |
| `C68` | Aes Exchange Attack (NBLK06) | attack | [c68_aes_exchange_attack.py](../../../../challenges/c68_aes_exchange_attack.py) |
| `C71` | Aes256 Key Schedule Inversion (NBLK09) | attack | [c71_aes256_key_schedule_inversion.py](../../../../challenges/c71_aes256_key_schedule_inversion.py) |
| `C75` | Des Weak And Semiweak Orbits (NBLK13) | attack | [c75_des_weak_and_semiweak_orbits.py](../../../../challenges/c75_des_weak_and_semiweak_orbits.py) |
| `C78` | Kasumi 6Round Impossible Differential (NBLK16) | attack | [c78_kasumi_6round_impossible_differential.py](../../../../challenges/c78_kasumi_6round_impossible_differential.py) |
| `C79` | Simon32 64 Milp Trail Search (NBLK17) | attack | [c79_simon32_64_milp_trail_search.py](../../../../challenges/c79_simon32_64_milp_trail_search.py) |
| `C80` | Speck32 64 Rotational Xor (NBLK18) | attack | [c80_speck32_64_rotational_xor.py](../../../../challenges/c80_speck32_64_rotational_xor.py) |
| `C81` | Sm4 Linear Hull Key Recovery (NBLK19) | attack | [c81_sm4_linear_hull_key_recovery.py](../../../../challenges/c81_sm4_linear_hull_key_recovery.py) |
| `C84` | Tea Xtea Related Key Recovery (NBLK22) | attack | [c84_tea_xtea_related_key_recovery.py](../../../../challenges/c84_tea_xtea_related_key_recovery.py) |
| `C85` | Feistel Slide Attack Period2 (NBLK23) | attack | [c85_feistel_slide_attack_period2.py](../../../../challenges/c85_feistel_slide_attack_period2.py) |
| `C88` | Mmo Hash Fixed Point Collision (NBLK26) | attack | [c88_mmo_hash_fixed_point_collision.py](../../../../challenges/c88_mmo_hash_fixed_point_collision.py) |

## hard (23)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C46` | AES-CBC PKCS#7 Padding Oracle Attack (20 seeded messages). | attack | [c46_cbc_padding_oracle.py](../../../../challenges/c46_cbc_padding_oracle.py) |
| `C47` | AES-ECB Byte-at-a-Time Chosen-Plaintext Oracle Attack (Cryptopals #12) | attack | [c47_aes_ecb_byte_at_a_time.py](../../../../challenges/c47_aes_ecb_byte_at_a_time.py) |
| `C48` | AES-CBC IV == Key Key-Recovery Attack (Cryptopals #27) | attack | [c48_aes_cbc_iv_equals_key.py](../../../../challenges/c48_aes_cbc_iv_equals_key.py) |
| `C49` | AES-ECB Cut-and-Paste Block-Splicing Attack (Cryptopals #13) | attack | [c49_aes_ecb_cut_and_paste.py](../../../../challenges/c49_aes_ecb_cut_and_paste.py) |
| `C50` | AES-ECB Byte-at-a-Time with Unknown Random Prefix (Cryptopals #14) | attack | [c50_aes_ecb_random_prefix_oracle.py](../../../../challenges/c50_aes_ecb_random_prefix_oracle.py) |
| `C51` | AES-CTR Fixed-Nonce Many-Time-Pad Attack (Cryptopals #20) | attack | [c51_ctr_many_time_pad_crack.py](../../../../challenges/c51_ctr_many_time_pad_crack.py) |
| `C52` | Meet-in-the-Middle Attack on Double-AES (12-Bit Reduced Keys) | attack | [c52_mitm_double_aes.py](../../../../challenges/c52_mitm_double_aes.py) |
| `C53` | AES-128-CFB Unauthenticated Bit-Flipping Forgery | attack | [c53_aes_cfb_bitflip_forgery.py](../../../../challenges/c53_aes_cfb_bitflip_forgery.py) |
| `C54` | AES-128-OFB IV-Reuse Keystream Recovery | attack | [c54_aes_ofb_iv_reuse.py](../../../../challenges/c54_aes_ofb_iv_reuse.py) |
| `C55` | 2-Round Feistel Cipher Chosen-Plaintext Key Recovery | attack | [c55_feistel_2round_kpa_break.py](../../../../challenges/c55_feistel_2round_kpa_break.py) |
| `C56` | AES-CBC Predictable-IV IND-CPA Distinguisher (BEAST-Style) | attack | [c56_aes_cbc_chosen_iv_distinguisher.py](../../../../challenges/c56_aes_cbc_chosen_iv_distinguisher.py) |
| `C57` | Feistel / DES Weak-Key Involution Property (E_K(E_K(P)) = P) | attack | [c57_des_weak_key_involution.py](../../../../challenges/c57_des_weak_key_involution.py) |
| `C58` | AES-CBC First-Block Arbitrary Forgery via IV Manipulation | attack | [c58_aes_cbc_iv_first_block_forge.py](../../../../challenges/c58_aes_cbc_iv_first_block_forge.py) |
| `C59` | TEA (Tiny Encryption Algorithm) Equivalent-Key Collision | attack | [c59_tea_equivalent_keys_property.py](../../../../challenges/c59_tea_equivalent_keys_property.py) |
| `C60` | AES-128 4-Round Square / Integral Key-Recovery Attack | attack | [c60_aes128_4round_square_attack.py](../../../../challenges/c60_aes128_4round_square_attack.py) |
| `C61` | The "ECB Penguin" — Seeing a Secret 2D Pattern Through Unbroken AES-256 | attack | [c61_aes_ecb_penguin_structural_leak.py](../../../../challenges/c61_aes_ecb_penguin_structural_leak.py) |
| `C62` | EFAIL OpenPGP CFB Gadget Malleability Exfiltration | attack | [c62_pgp_efail_cfb_malleability_exfiltration.py](../../../../challenges/c62_pgp_efail_cfb_malleability_exfiltration.py) |
| `C66` | Aes Invariant Subspace Trail (NBLK04) | attack | [c66_aes_invariant_subspace_trail.py](../../../../challenges/c66_aes_invariant_subspace_trail.py) |
| `C67` | AES-128 1-Round Truncated Differential Distinguisher (NBLK05) | attack | [c67_aes_yoyo_distinguisher.py](../../../../challenges/c67_aes_yoyo_distinguisher.py) |
| `C69` | Aes128 Dfa Piret Quisquater (NBLK07) | attack | [c69_aes128_dfa_piret_quisquater.py](../../../../challenges/c69_aes128_dfa_piret_quisquater.py) |
| `C73` | Des 6Round Differential (NBLK11) | attack | [c73_des_6round_differential.py](../../../../challenges/c73_des_6round_differential.py) |
| `C74` | Des 8Round Linear Matsui (NBLK12) | attack | [c74_des_8round_linear_matsui.py](../../../../challenges/c74_des_8round_linear_matsui.py) |
| `C76` | Present80 Differential Key Recovery (NBLK14) | attack | [c76_present80_differential_key_recovery.py](../../../../challenges/c76_present80_differential_key_recovery.py) |

## advanced (6)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C63` | Aes128 4Round Integral Key Recovery (NBLK01) | attack | [c63_aes128_4round_integral_key_recovery.py](../../../../challenges/c63_aes128_4round_integral_key_recovery.py) |
| `C64` | Aes128 5Round Impossible Differential (NBLK02) | attack | [c64_aes128_5round_impossible_differential.py](../../../../challenges/c64_aes128_5round_impossible_differential.py) |
| `C70` | Aes128 Dfa Round8 Unknown Plaintext (NBLK08) | attack | [c70_aes128_dfa_round8_unknown_plaintext.py](../../../../challenges/c70_aes128_dfa_round8_unknown_plaintext.py) |
| `C72` | Des 2Key 3Des Meet In Middle (NBLK10) | attack | [c72_des_2key_3des_meet_in_middle.py](../../../../challenges/c72_des_2key_3des_meet_in_middle.py) |
| `C86` | Xts Tweak Collision Key Recovery (NBLK24) | attack | [c86_xts_tweak_collision_key_recovery.py](../../../../challenges/c86_xts_tweak_collision_key_recovery.py) |
| `C87` | Ff31 Tweak Recovery Forgery (NBLK25) | attack | [c87_ff31_tweak_recovery_forgery.py](../../../../challenges/c87_ff31_tweak_recovery_forgery.py) |

## extra (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C65` | AES-256 Related-Key Differential / Biclique Distinguisher | attack | [c65_aes256_biclique_related_key.py](../../../../challenges/c65_aes256_biclique_related_key.py) |
| `C77` | Gift64 Division Property Integral (NBLK15) | attack | [c77_gift64_division_property_integral.py](../../../../challenges/c77_gift64_division_property_integral.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
