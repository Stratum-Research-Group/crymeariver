# Chapter 5 · `MAC` — MACs, KDFs, PRFs, commitments, token signature confusion

**Volume I** · chapter 5 of 6 · block `MAC` · `C181`–`C247` · 67 items

Domain as the registry defines it: MACs, KDFs, PRFs, commitments, token signature confusion.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/SYMMETRIC_AEAD_AND_HASH.md](../../../../docs/SYMMETRIC_AEAD_AND_HASH.md)

Tiers present: easy 12 · medium 46 · hard 8 · advanced 1

Tiers absent: extra

Kind: attack 33 · model 34

## easy (12)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C181` | Memory-Hard Scrypt KDF vs Unsalted SHA-256 Rainbow-Table Precomputation. | model | [c181_scrypt_vs_sha256.py](../../../../challenges/c181_scrypt_vs_sha256.py) |
| `C182` | Truncated KDF Output Multi-User Key Collision vs. Full 256-Bit HKDF | model | [c182_truncated_kdf_key_collision.py](../../../../challenges/c182_truncated_kdf_key_collision.py) |
| `C183` | Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding | model | [c183_starknet_cairo_pedersen_shift_point.py](../../../../challenges/c183_starknet_cairo_pedersen_shift_point.py) |
| `C184` | RFC 6070 PBKDF2-HMAC-SHA1 Official Vector Conformance | model | [c184_rfc6070_pbkdf2_hmac_sha1_conformance.py](../../../../challenges/c184_rfc6070_pbkdf2_hmac_sha1_conformance.py) |
| `C185` | RFC 4231 HMAC-SHA256 Official Test Case 1 Conformance | model | [c185_rfc4231_hmac_sha256_conformance.py](../../../../challenges/c185_rfc4231_hmac_sha256_conformance.py) |
| `C186` | RFC 9381 ECVRF Output Uniqueness & Grinding Prevention | model | [c186_vrf_ecvrf_uniqueness_determinism_check.py](../../../../challenges/c186_vrf_ecvrf_uniqueness_determinism_check.py) |
| `C187` | C187 [MODEL]: SD-JWT-VC (IETF) Selective-Disclosure Salt & `sd_hash` Binding Guard. | model | [c187_sd_jwt_vc_sd_hash_guard.py](../../../../challenges/c187_sd_jwt_vc_sd_hash_guard.py) |
| `C188` | C188 [MODEL]: SPIFFE JWT-SVID `aud` & `exp` Validation Guard. | model | [c188_spiffe_jwt_svid_aud_exp_guard.py](../../../../challenges/c188_spiffe_jwt_svid_aud_exp_guard.py) |
| `C238` | Cbc Mac Variable Length Extension (NMAC07) | attack | [c238_cbc_mac_variable_length_extension.py](../../../../challenges/c238_cbc_mac_variable_length_extension.py) |
| `C239` | Cmac Subkey Collision (NMAC08) | attack | [c239_cmac_subkey_collision.py](../../../../challenges/c239_cmac_subkey_collision.py) |
| `C246` | Pedersen Small Order Binding Break (NMAC15) | attack | [c246_pedersen_small_order_binding_break.py](../../../../challenges/c246_pedersen_small_order_binding_break.py) |
| `C247` | Jwt Alg Confusion Real Forgery (NMAC16) | attack | [c247_jwt_alg_confusion_real_forgery.py](../../../../challenges/c247_jwt_alg_confusion_real_forgery.py) |

## medium (46)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C189` | Weak Unsalted SHA-256 KDF Brute-Force vs PBKDF2-HMAC-SHA256 Stretch. | model | [c189_weak_kdf_vs_pbkdf2.py](../../../../challenges/c189_weak_kdf_vs_pbkdf2.py) |
| `C190` | Merkle Tree Second-Preimage / Leaf-Node Confusion Attack. | model | [c190_merkle_second_preimage.py](../../../../challenges/c190_merkle_second_preimage.py) |
| `C191` | JWT alg:none & RS256-to-HS256 Key-Confusion Forgery. | model | [c191_jwt_key_confusion.py](../../../../challenges/c191_jwt_key_confusion.py) |
| `C192` | HKDF-SHA256 Domain-Separation & Key-Reuse Collision Demo. | model | [c192_hkdf_domain_separation.py](../../../../challenges/c192_hkdf_domain_separation.py) |
| `C193` | CBC-MAC Variable-Length Message Forgery vs Length-Prefixed / HMAC Control. | attack | [c193_cbcmac_forgery.py](../../../../challenges/c193_cbcmac_forgery.py) |
| `C194` | HKDF-Extract Entropy Extraction from Biased IKM. | model | [c194_hkdf_entropy_extract.py](../../../../challenges/c194_hkdf_entropy_extract.py) |
| `C195` | Weak 16-Bit HMAC Key Exhaustive Search vs 256-Bit Key Control | attack | [c195_hmac_short_key_bruteforce.py](../../../../challenges/c195_hmac_short_key_bruteforce.py) |
| `C196` | Password-Hash Salt Reuse Collision vs Per-User Random Salt | attack | [c196_pbkdf2_salt_reuse.py](../../../../challenges/c196_pbkdf2_salt_reuse.py) |
| `C197` | RFC 5869 HKDF-SHA256 Output Length Limit (255 * HashLen) | model | [c197_hkdf_expand_limit.py](../../../../challenges/c197_hkdf_expand_limit.py) |
| `C198` | 8-Bit Truncated HMAC-SHA512 Blind Forgery vs Full 512-Bit Tag | model | [c198_hmac_truncation_forgery.py](../../../../challenges/c198_hmac_truncation_forgery.py) |
| `C199` | RFC 5869 HKDFExpand Equivalence vs Full HKDF | model | [c199_hkdf_expand_equivalence.py](../../../../challenges/c199_hkdf_expand_equivalence.py) |
| `C200` | RFC 7914 Scrypt Cost-Parameter Scaling (n=2^12 vs n=2^14) | model | [c200_scrypt_cost_scaling.py](../../../../challenges/c200_scrypt_cost_scaling.py) |
| `C201` | RFC 5869 HKDF-SHA512 vs HKDF-SHA256 & 16,320-Byte Ceiling | model | [c201_hkdf_sha512_ceiling.py](../../../../challenges/c201_hkdf_sha512_ceiling.py) |
| `C202` | HMAC-SHA256 Equivalent-Key Collisions | attack | [c202_hmac_equivalent_keys.py](../../../../challenges/c202_hmac_equivalent_keys.py) |
| `C203` | PBKDF2-HMAC-SHA256 Long-Password Equivalence Collision | attack | [c203_pbkdf2_hmac_key_wrap_equiv.py](../../../../challenges/c203_pbkdf2_hmac_key_wrap_equiv.py) |
| `C204` | Byte-by-Byte HMAC Forgery via Early-Exit Prefix-Length Oracle | attack | [c204_hmac_prefix_oracle_forgery.py](../../../../challenges/c204_hmac_prefix_oracle_forgery.py) |
| `C205` | HKDF-SHA256 RFC 5869 `salt=None` vs All-Zero Salt Equivalence | attack | [c205_hkdf_salt_zero_vs_empty.py](../../../../challenges/c205_hkdf_salt_zero_vs_empty.py) |
| `C206` | PBKDF2-HMAC-SHA256 Single-Iteration (iter=1) Low-Entropy PIN Crack | attack | [c206_pbkdf2_iter1_pin_crack.py](../../../../challenges/c206_pbkdf2_iter1_pin_crack.py) |
| `C207` | OPRF / PrivacyPass Missing DLEQ Proof Key-Mismatch Tagging Attack | model | [c207_oprf_missing_dleq_tagging.py](../../../../challenges/c207_oprf_missing_dleq_tagging.py) |
| `C208` | Pedersen Commitment Binding Break via Known Discrete-Log Trapdoor | model | [c208_pedersen_trapdoor_equivocation.py](../../../../challenges/c208_pedersen_trapdoor_equivocation.py) |
| `C209` | Unsalted Fast-Hash Rainbow-Table Precomputation vs. Salted Memory-Hard scrypt | model | [c209_rainbow_table_vs_salted_scrypt.py](../../../../challenges/c209_rainbow_table_vs_salted_scrypt.py) |
| `C210` | HKDF-Extract Low-Entropy PIN Misuse vs. Memory-Hard scrypt Pre-Stretching | model | [c210_hkdf_low_entropy_pin_misuse.py](../../../../challenges/c210_hkdf_low_entropy_pin_misuse.py) |
| `C211` | HMAC-SHA256 Long-Key (`len(K) > 64`) Equivalence to `SHA256(K)` (RFC 2104) | model | [c211_hmac_long_key_equivalence.py](../../../../challenges/c211_hmac_long_key_equivalence.py) |
| `C212` | WOTS+ Missing Checksum-Chain Verification — Forward-Hash Forgery | model | [c212_wots_missing_checksum_forgery.py](../../../../challenges/c212_wots_missing_checksum_forgery.py) |
| `C213` | HKDF-Expand `info` Concatenation Ambiguity & Cross-Context Key Confusion | model | [c213_hkdf_expand_info_ambiguity_confusion.py](../../../../challenges/c213_hkdf_expand_info_ambiguity_confusion.py) |
| `C214` | Reduced-Round SipHash (c=1, d=0) Differential Bias & HashDoS Fix | model | [c214_siphash_key_recovery_short_rounds.py](../../../../challenges/c214_siphash_key_recovery_short_rounds.py) |
| `C215` | COSE / CBOR (RFC 9052) Duplicate Map-Key Header Smuggling | model | [c215_cose_cbor_duplicate_map_key_bypass.py](../../../../challenges/c215_cose_cbor_duplicate_map_key_bypass.py) |
| `C216` | Pedersen Commitment Known-Trapdoor (log_g h) Binding Break | model | [c216_pedersen_commitment_discrete_log_trapdoor_break.py](../../../../challenges/c216_pedersen_commitment_discrete_log_trapdoor_break.py) |
| `C217` | RFC 5869 Official Test Vector Conformance — HKDF-SHA256 | model | [c217_rfc5869_hkdf_sha256_test_vector.py](../../../../challenges/c217_rfc5869_hkdf_sha256_test_vector.py) |
| `C218` | RFC 7914 Scrypt Password KDF Official Vector Conformance | model | [c218_rfc7914_scrypt_kdf_conformance.py](../../../../challenges/c218_rfc7914_scrypt_kdf_conformance.py) |
| `C219` | RFC 4493 AES-128-CMAC Official Test Vector Conformance | model | [c219_rfc4493_aes_cmac_conformance.py](../../../../challenges/c219_rfc4493_aes_cmac_conformance.py) |
| `C220` | C220 [MODEL]: COSE/CBOR (RFC 9052 / RFC 8949) Binary Duplicate Map-Key Differential. | model | [c220_cose_cbor_duplicate_key.py](../../../../challenges/c220_cose_cbor_duplicate_key.py) |
| `C221` | JWT kid allowlist and asymmetric EdDSA verification (no HS256 confusion). | model | [c221_jwt_kid_traversal_key_confusion_guard.py](../../../../challenges/c221_jwt_kid_traversal_key_confusion_guard.py) |
| `C222` | FROST threshold Schnorr commitment binding and nonce-reuse guard. | model | [c222_frost_commitment_reuse_binding_guard.py](../../../../challenges/c222_frost_commitment_reuse_binding_guard.py) |
| `C223` | KDF memory/iteration cost downgrade attack. | attack | [c223_kdf_memory_cost_downgrade_attack.py](../../../../challenges/c223_kdf_memory_cost_downgrade_attack.py) |
| `C224` | HMAC long-key (> block_size) prehash-skip attack + RFC 4231 Case 6. | attack | [c224_hmac_long_key_prehash_skip_attack.py](../../../../challenges/c224_hmac_long_key_prehash_skip_attack.py) |
| `C225` | SLH-DSA (SPHINCS+) WOTS+ checksum omission forgery attack. | attack | [c225_slhdsa_wots_checksum_omission_attack.py](../../../../challenges/c225_slhdsa_wots_checksum_omission_attack.py) |
| `C226` | JWT jku SSRF and embedded jwk header injection attack. | attack | [c226_jwt_jku_ssrf_jwk_injection_attack.py](../../../../challenges/c226_jwt_jku_ssrf_jwk_injection_attack.py) |
| `C227` | HKDF-Extract salt omission vs RFC 5869 Test Case 1. | attack | [c227_hkdf_extract_salt_omission_attack.py](../../../../challenges/c227_hkdf_extract_salt_omission_attack.py) |
| `C233` | Hmac Truncated 8Bit Forgery (NMAC02) | attack | [c233_hmac_truncated_8bit_forgery.py](../../../../challenges/c233_hmac_truncated_8bit_forgery.py) |
| `C234` | Kmac Shake Domain Extension (NMAC03) | attack | [c234_kmac_shake_domain_extension.py](../../../../challenges/c234_kmac_shake_domain_extension.py) |
| `C236` | Poly1305 R Clamp Omission (NMAC05) | attack | [c236_poly1305_r_clamp_omission.py](../../../../challenges/c236_poly1305_r_clamp_omission.py) |
| `C237` | Gmac H Recovery Nonce Reuse (NMAC06) | attack | [c237_gmac_h_recovery_nonce_reuse.py](../../../../challenges/c237_gmac_h_recovery_nonce_reuse.py) |
| `C240` | Pbkdf2 Gpu Cost Crack (NMAC09) | attack | [c240_pbkdf2_gpu_cost_crack.py](../../../../challenges/c240_pbkdf2_gpu_cost_crack.py) |
| `C243` | Hkdf Salt Omission Cross Protocol (NMAC12) | attack | [c243_hkdf_salt_omission_cross_protocol.py](../../../../challenges/c243_hkdf_salt_omission_cross_protocol.py) |
| `C244` | Hkdf Expand Info Collision (NMAC13) | attack | [c244_hkdf_expand_info_collision.py](../../../../challenges/c244_hkdf_expand_info_collision.py) |

## hard (8)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C228` | CBC-MAC Attacker-Controlled IV Forgery (Cryptopals #49) | attack | [c228_cbc_mac_iv_forgery.py](../../../../challenges/c228_cbc_mac_iv_forgery.py) |
| `C229` | JWT `alg: none` Signature-Stripping Authentication Bypass | attack | [c229_jwt_alg_none_bypass.py](../../../../challenges/c229_jwt_alg_none_bypass.py) |
| `C230` | Memory-Hard KDF Static-Salt & Low-Cost TMTO Precomputation Attack | attack | [c230_argon2_zero_salt_lane_collision.py](../../../../challenges/c230_argon2_zero_salt_lane_collision.py) |
| `C231` | Kubernetes ServiceAccount JWT audience confusion attack. | attack | [c231_k8s_sa_jwt_audience_confusion_attack.py](../../../../challenges/c231_k8s_sa_jwt_audience_confusion_attack.py) |
| `C232` | Hmac Inner State Leak Key Recovery (NMAC01) | attack | [c232_hmac_inner_state_leak_key_recovery.py](../../../../challenges/c232_hmac_inner_state_leak_key_recovery.py) |
| `C241` | Scrypt Tmto Downgrade (NMAC10) | attack | [c241_scrypt_tmto_downgrade.py](../../../../challenges/c241_scrypt_tmto_downgrade.py) |
| `C242` | Argon2I Cache Timing Trace (NMAC11) | attack | [c242_argon2i_cache_timing_trace.py](../../../../challenges/c242_argon2i_cache_timing_trace.py) |
| `C245` | Ecvrf Cofactor Grinding Uniqueness (NMAC14) | attack | [c245_ecvrf_cofactor_grinding_uniqueness.py](../../../../challenges/c245_ecvrf_cofactor_grinding_uniqueness.py) |

## advanced (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C235` | Poly1305 R Reuse Lattice (NMAC04) | attack | [c235_poly1305_r_reuse_lattice.py](../../../../challenges/c235_poly1305_r_reuse_lattice.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
