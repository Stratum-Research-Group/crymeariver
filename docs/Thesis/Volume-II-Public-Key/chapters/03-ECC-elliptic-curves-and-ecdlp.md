# Chapter 3 · `ECC` — Elliptic curves, ECDLP, ECDSA, EdDSA, and DH

**Volume II** · chapter 3 of 4 · block `ECC` · `C483`–`C623` · 141 items

Domain as the registry defines it: Elliptic curves, ECDLP, ECDSA, EdDSA, and DH.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/ECC_DLOG_AND_PAIRINGS.md](../../../../docs/ECC_DLOG_AND_PAIRINGS.md)

Tiers present: easy 20 · medium 82 · hard 30 · advanced 7 · extra 2

Tiers absent: none

Kind: attack 75 · model 66

## easy (20)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C483` | Bitcoin SIGHASH_SINGLE Out-of-Range Index Hash=1 Bug | model | [c483_ecdsa_sighash_single_bug_bitcoin_zero_hash.py](../../../../challenges/c483_ecdsa_sighash_single_bug_bitcoin_zero_hash.py) |
| `C484` | secp256k1 GLV Endomorphism Cube-Root-of-Unity Verification | model | [c484_ecdsa_secp256k1_endomorphism_glv_check.py](../../../../challenges/c484_ecdsa_secp256k1_endomorphism_glv_check.py) |
| `C485` | Ed25519 ZIP-215 vs. Strict Consensus Chain-Split Edge Case | model | [c485_ed25519_zip215_cofactor_ambiguity_split.py](../../../../challenges/c485_ed25519_zip215_cofactor_ambiguity_split.py) |
| `C486` | Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection | model | [c486_ed448_goldilocks_cofactor_4_validation.py](../../../../challenges/c486_ed448_goldilocks_cofactor_4_validation.py) |
| `C487` | NIST P-256 Point-at-Infinity Public Key Verification Bypass | model | [c487_secp256r1_invalid_point_infinity_bypass.py](../../../../challenges/c487_secp256r1_invalid_point_infinity_bypass.py) |
| `C488` | BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA | model | [c488_circom_eddsa_babyjubjub_cofactor_8.py](../../../../challenges/c488_circom_eddsa_babyjubjub_cofactor_8.py) |
| `C489` | Blind Schnorr / Okamoto-Schnorr ROS Attack (Concurrent Sessions) | model | [c489_blind_ecdsa_ros_concurrent_sessions.py](../../../../challenges/c489_blind_ecdsa_ros_concurrent_sessions.py) |
| `C490` | C490 [MODEL]: Signal PQXDH One-Time Post-Quantum Prekey (`PQOPK`) Consumption Guard. | model | [c490_signal_pqxdh_pqopk_guard.py](../../../../challenges/c490_signal_pqxdh_pqopk_guard.py) |
| `C491` | C491 [MODEL]: Threshold ECDSA Presignature Single-Use Consumption Guard. | model | [c491_mpc_ecdsa_presignature_single_use_guard.py](../../../../challenges/c491_mpc_ecdsa_presignature_single_use_guard.py) |
| `C492` | C492 [MODEL]: X-Wing (ML-KEM-768 + X25519) Ciphertext-Binding Combiner Guard. | model | [c492_xwing_mlkem_x25519_combiner_guard.py](../../../../challenges/c492_xwing_mlkem_x25519_combiner_guard.py) |
| `C493` | PQXDH one-time prekey (OPK) exhaustion downgrade attack. | model | [c493_pqxdh_opk_exhaustion_downgrade.py](../../../../challenges/c493_pqxdh_opk_exhaustion_downgrade.py) |
| `C494` | Weierstrass quadratic-twist invalid-curve point validation attack. | model | [c494_weierstrass_quadratic_twist_dlog.py](../../../../challenges/c494_weierstrass_quadratic_twist_dlog.py) |
| `C495` | ECDSA LCG nonce prediction key-recovery attack vs RFC 6979. | model | [c495_ecdsa_lcg_nonce_prediction.py](../../../../challenges/c495_ecdsa_lcg_nonce_prediction.py) |
| `C600` | Ecdsa Hash Truncation Mismatch (NECC09) | attack | [c600_ecdsa_hash_truncation_mismatch.py](../../../../challenges/c600_ecdsa_hash_truncation_mismatch.py) |
| `C605` | Ed25519 Small Order Table Bypass (NECC14) | attack | [c605_ed25519_small_order_table_bypass.py](../../../../challenges/c605_ed25519_small_order_table_bypass.py) |
| `C606` | Ed25519 Zip215 Split Decision (NECC15) | attack | [c606_ed25519_zip215_split_decision.py](../../../../challenges/c606_ed25519_zip215_split_decision.py) |
| `C607` | X25519 Zero Shared Twist (NECC16) | attack | [c607_x25519_zero_shared_twist.py](../../../../challenges/c607_x25519_zero_shared_twist.py) |
| `C617` | Ecdsa Der Leniency Accept (NECC26) | attack | [c617_ecdsa_der_leniency_accept.py](../../../../challenges/c617_ecdsa_der_leniency_accept.py) |
| `C621` | Ecdsa Zero R Omission (NECC30) | attack | [c621_ecdsa_zero_r_omission.py](../../../../challenges/c621_ecdsa_zero_r_omission.py) |
| `C622` | Ecdsa Low S Malleability Chain (NECC31) | attack | [c622_ecdsa_low_s_malleability_chain.py](../../../../challenges/c622_ecdsa_low_s_malleability_chain.py) |

## medium (82)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C496` | ECDSA Signature Malleability (s vs n - s) & Low-s Canonicalization. | attack | [c496_ecdsa_malleability.py](../../../../challenges/c496_ecdsa_malleability.py) |
| `C497` | X25519 / Ed25519 Small-Order Point (Cofactor-8 Torsion) Check. | model | [c497_x25519_small_order.py](../../../../challenges/c497_x25519_small_order.py) |
| `C498` | Unauthenticated Diffie-Hellman MitM vs Signed-Ephemeral ECDHE. | model | [c498_dh_mitm_vs_signed_ecdhe.py](../../../../challenges/c498_dh_mitm_vs_signed_ecdhe.py) |
| `C499` | Ed25519 Deterministic Signing & Domain-Separation Context Check. | model | [c499_ed25519_context_sep.py](../../../../challenges/c499_ed25519_context_sep.py) |
| `C500` | X25519 Scalar Clamping & Bit-Masking Invariants (RFC 7748). | model | [c500_x25519_clamping.py](../../../../challenges/c500_x25519_clamping.py) |
| `C501` | Static-Static DH Forward-Secrecy Failure vs Ephemeral ECDHE. | attack | [c501_forward_secrecy_ecdhe.py](../../../../challenges/c501_forward_secrecy_ecdhe.py) |
| `C502` | Ed25519 Batch Verification & Single-Invalid-Signature Detection. | model | [c502_ed25519_batch_verify.py](../../../../challenges/c502_ed25519_batch_verify.py) |
| `C503` | Diffie-Hellman Malicious Peer Public Key (pub=1 / pub=p-1) Collapse | model | [c503_dh_generator_validation.py](../../../../challenges/c503_dh_generator_validation.py) |
| `C504` | RFC 6979 Deterministic ECDSA Nonce Derivation (HMAC-DRBG) | model | [c504_ecdsa_rfc6979_determinism.py](../../../../challenges/c504_ecdsa_rfc6979_determinism.py) |
| `C505` | Ed25519 RFC 8032 Canonical S < L Malleability Rejection | model | [c505_ed25519_canonical_s_check.py](../../../../challenges/c505_ed25519_canonical_s_check.py) |
| `C506` | NIST P-256 ECDH Off-Curve Public Key Point Rejection | model | [c506_p256_offcurve_point_rejection.py](../../../../challenges/c506_p256_offcurve_point_rejection.py) |
| `C507` | RFC 7748 X448 (Curve448) 56-Byte ECDH Key Agreement | model | [c507_x448_key_agreement.py](../../../../challenges/c507_x448_key_agreement.py) |
| `C508` | RFC 8032 Ed448 (114-Byte Signature) Sign/Verify & Tamper Rejection | model | [c508_ed448_sign_verify.py](../../../../challenges/c508_ed448_sign_verify.py) |
| `C509` | secp256k1 ECDSA Sign/Verify & BIP-62 Low-S Canonicalization | model | [c509_ecdsa_secp256k1_low_s.py](../../../../challenges/c509_ecdsa_secp256k1_low_s.py) |
| `C510` | X.509 v3 Ed25519 Self-Signed Certificate Verification & TBS Tamper Check | model | [c510_x509_ed25519_cert_verify.py](../../../../challenges/c510_x509_ed25519_cert_verify.py) |
| `C511` | ECDSA r=0 / s=0 Signature Verification Bypass (Psychic Signatures) | model | [c511_ecdsa_zero_sig_bypass.py](../../../../challenges/c511_ecdsa_zero_sig_bypass.py) |
| `C512` | Elliptic Curve Quadratic-Twist ECDH Small-Subgroup Key-Bit Leak | model | [c512_ecdh_twist_security_leak.py](../../../../challenges/c512_ecdh_twist_security_leak.py) |
| `C513` | Ed25519 Cofactor / Identity Public-Key Verification Bypass | model | [c513_ed25519_small_order_pubkey_bypass.py](../../../../challenges/c513_ed25519_small_order_pubkey_bypass.py) |
| `C514` | ECDSA Raw-Message Truncation Confusion Forgery | attack | [c514_ecdsa_hash_truncation_confusion.py](../../../../challenges/c514_ecdsa_hash_truncation_confusion.py) |
| `C515` | ECDSA Low-r Signature Grinding Bias Distinguisher | attack | [c515_ecdsa_low_r_grinding_distinguisher.py](../../../../challenges/c515_ecdsa_low_r_grinding_distinguisher.py) |
| `C516` | Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p) | model | [c516_smart_anomalous_ecdlp.py](../../../../challenges/c516_smart_anomalous_ecdlp.py) |
| `C517` | MOV / Low-Embedding-Degree Supersingular ECDLP Reduction | model | [c517_mov_supersingular_ecdlp.py](../../../../challenges/c517_mov_supersingular_ecdlp.py) |
| `C518` | Diffie-Hellman Small-Subgroup Confinement + Pohlig-Hellman CRT Recovery | model | [c518_dh_subgroup_pohlig_crt.py](../../../../challenges/c518_dh_subgroup_pohlig_crt.py) |
| `C519` | Curveball (CVE-2020-0601) — ECC Custom Generator Spoofing | model | [c519_curveball_cve_2020_0601.py](../../../../challenges/c519_curveball_cve_2020_0601.py) |
| `C520` | ECVRF Non-Unique Output Grinding via Cofactor Torsion vs. RFC 9381 | model | [c520_ecvrf_cofactor_uniqueness.py](../../../../challenges/c520_ecvrf_cofactor_uniqueness.py) |
| `C521` | SIDH / Isogeny Torsion-Point Auxiliary-Information Attack (Castryck-Decru Model) | model | [c521_sidh_torsion_aux.py](../../../../challenges/c521_sidh_torsion_aux.py) |
| `C522` | JWE ECDH-ES Invalid-Curve Key Recovery (CVE-2017-11424) | model | [c522_jwe_invalid_curve_cve_2017_11424.py](../../../../challenges/c522_jwe_invalid_curve_cve_2017_11424.py) |
| `C523` | Diffie-Hellman Logjam (CVE-2015-4000) — Shared-Prime Precomputation | model | [c523_dh_logjam_precomputation.py](../../../../challenges/c523_dh_logjam_precomputation.py) |
| `C524` | x-Only ECDH Quadratic-Twist Confinement Attack vs. Twist-Secure Curve25519 | model | [c524_ecdh_twist_confinement.py](../../../../challenges/c524_ecdh_twist_confinement.py) |
| `C525` | Ed25519 / Schnorr Unclamped Zero/Order-Multiple Scalar Small-Subgroup Key | attack | [c525_ed25519_unclamped_identity_key.py](../../../../challenges/c525_ed25519_unclamped_identity_key.py) |
| `C526` | ECDSA Public-Input-Only Nonce (`k = H(msg)`) Total Key Recovery vs. RFC 6979 | model | [c526_ecdsa_public_only_nonce.py](../../../../challenges/c526_ecdsa_public_only_nonce.py) |
| `C527` | Forked-VM PRNG State Reuse — Cross-Process ECDSA Nonce Collision | model | [c527_vm_fork_prng_ecdsa_reuse.py](../../../../challenges/c527_vm_fork_prng_ecdsa_reuse.py) |
| `C528` | Ed25519 / Schnorr Non-Canonical Field Encoding (`x + p`) Malleability | attack | [c528_ed25519_noncanonical_r_encoding.py](../../../../challenges/c528_ed25519_noncanonical_r_encoding.py) |
| `C529` | Schnorr / EdDSA Missing Identity-Point Rejection (`R = O`, `pk = O`, `s = 0`) | attack | [c529_schnorr_identity_point_bypass.py](../../../../challenges/c529_schnorr_identity_point_bypass.py) |
| `C530` | ECVRF Non-Unique Output Grinding via Low-Order Torsion Point | model | [c530_vrf_ecvrf_nonunique_cofactor_grinding.py](../../../../challenges/c530_vrf_ecvrf_nonunique_cofactor_grinding.py) |
| `C531` | Threshold ECDSA (GG18 / BitForge-Style) Missing Paillier MtA Range Proof | model | [c531_threshold_ecdsa_gg18_missing_paillier_range_proof.py](../../../../challenges/c531_threshold_ecdsa_gg18_missing_paillier_range_proof.py) |
| `C532` | Signal X3DH Missing One-Time Prekey (OPK) Handshake Replay | model | [c532_signal_x3dh_missing_opk_replay.py](../../../../challenges/c532_signal_x3dh_missing_opk_replay.py) |
| `C533` | FROST / MuSig1 Parallel-Session Nonce-Linearity Forgery | model | [c533_frost_threshold_schnorr_drijvers_parallel.py](../../../../challenges/c533_frost_threshold_schnorr_drijvers_parallel.py) |
| `C534` | EdDSA / Schnorr Batch Verification Missing Random Weights | model | [c534_eddsa_batch_verify_small_weight_cancellation.py](../../../../challenges/c534_eddsa_batch_verify_small_weight_cancellation.py) |
| `C535` | Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p) | model | [c535_smart_anomalous_curve_padic_dlog.py](../../../../challenges/c535_smart_anomalous_curve_padic_dlog.py) |
| `C536` | ECDSA Polynonce / Affine Nonce Recurrence Key Recovery | model | [c536_ecdsa_polynonce_quadratic_relation_recovery.py](../../../../challenges/c536_ecdsa_polynonce_quadratic_relation_recovery.py) |
| `C537` | Shanks Baby-Step Giant-Step (BSGS) Exact ECDLP Solver | model | [c537_babystep_giantstep_ecdlp_small_subgroup.py](../../../../challenges/c537_babystep_giantstep_ecdlp_small_subgroup.py) |
| `C538` | ECDSA Hidden Number Problem (HNP) 2D Gauss Lattice Reduction | model | [c538_ecdsa_lattice_biased_msb_hnp_2d.py](../../../../challenges/c538_ecdsa_lattice_biased_msb_hnp_2d.py) |
| `C539` | Java "Psychic Signatures" (CVE-2022-21449) — Forging ANY ECDSA Signature with (0, 0) | model | [c539_ecdsa_psychic_signature_zero_r_cve_2022_21449.py](../../../../challenges/c539_ecdsa_psychic_signature_zero_r_cve_2022_21449.py) |
| `C540` | Duplicate-Signature Key Selection (DSKS) — Stealing Ownership of an ECDSA Signature | model | [c540_dsks_ecdsa_public_key_recovery_claim.py](../../../../challenges/c540_dsks_ecdsa_public_key_recovery_claim.py) |
| `C541` | Extracting an ECC Private Key Using Points NOT on the Curve (Quadratic Twist) | model | [c541_ecdh_twist_security_invalid_curve_leak.py](../../../../challenges/c541_ecdh_twist_security_invalid_curve_leak.py) |
| `C542` | Logjam (CVE-2015-4000) Export DH Downgrade & Small-Prime DLOG Recovery | model | [c542_tls_logjam_512bit_export_dh_downgrade.py](../../../../challenges/c542_tls_logjam_512bit_export_dh_downgrade.py) |
| `C543` | BIP-340 / Taproot Odd-Y Point Negation Key-Tweak Mismatch | model | [c543_schnorr_taproot_tweak_missing_even_y.py](../../../../challenges/c543_schnorr_taproot_tweak_missing_even_y.py) |
| `C544` | X25519 All-Zero Shared Secret Low-Order Point Check | attack | [c544_x25519_all_zero_shared_secret_check.py](../../../../challenges/c544_x25519_all_zero_shared_secret_check.py) |
| `C545` | Solana Ed25519 Precompile Missing Instruction Program-ID Check | model | [c545_solana_ed25519_sysvar_missing_program_id.py](../../../../challenges/c545_solana_ed25519_sysvar_missing_program_id.py) |
| `C546` | Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery | attack | [c546_vdf_wesolowski_small_order_element_forgery.py](../../../../challenges/c546_vdf_wesolowski_small_order_element_forgery.py) |
| `C547` | Threshold ECDSA BitForge (CVE-2023-33241) Small-Factor Paillier Attack | model | [c547_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py](../../../../challenges/c547_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py) |
| `C548` | PQXDH / Hybrid KEM Combiner Non-IND-CCA2 Ciphertext-Swap Flaw | model | [c548_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py](../../../../challenges/c548_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py) |
| `C549` | Project Wycheproof Real-Library Conformance — ECDSA P-256 Strict DER | model | [c549_wycheproof_ecdsa_p256_strict_der.py](../../../../challenges/c549_wycheproof_ecdsa_p256_strict_der.py) |
| `C550` | Project Wycheproof Real-Library Conformance — X25519 Low-Order Points | model | [c550_wycheproof_x25519_low_order_points.py](../../../../challenges/c550_wycheproof_x25519_low_order_points.py) |
| `C551` | RFC 8032 / Wycheproof Ed25519 Real-Library Conformance | model | [c551_wycheproof_ed25519_rfc8032_conformance.py](../../../../challenges/c551_wycheproof_ed25519_rfc8032_conformance.py) |
| `C552` | RFC 7748 X448 Key Exchange Conformance & Low-Order Rejection | model | [c552_rfc7748_x448_conformance.py](../../../../challenges/c552_rfc7748_x448_conformance.py) |
| `C553` | RFC 8032 Ed448 Signature Conformance & Tamper Rejection | model | [c553_rfc8032_ed448_conformance.py](../../../../challenges/c553_rfc8032_ed448_conformance.py) |
| `C554` | Threshold ECDSA MtA share conversion and abort-on-fault guard. | model | [c554_threshold_ecdsa_mta_abort_guard.py](../../../../challenges/c554_threshold_ecdsa_mta_abort_guard.py) |
| `C555` | Branchy square-and-multiply exponentiation timing/power leak attack. | attack | [c555_branchy_montgomery_ladder_leak_attack.py](../../../../challenges/c555_branchy_montgomery_ladder_leak_attack.py) |
| `C556` | Ed25519 signature malleability (S >= L) attack. | attack | [c556_ed25519_small_order_malleability_attack.py](../../../../challenges/c556_ed25519_small_order_malleability_attack.py) |
| `C557` | X25519 all-zero shared secret (low-order point) attack. | attack | [c557_x25519_all_zero_shared_secret_attack.py](../../../../challenges/c557_x25519_all_zero_shared_secret_attack.py) |
| `C558` | Curve25519 cofactor-8 torsion leak vs RFC 7748 clamped X25519 guard. | attack | [c558_curve25519_cofactor8_torsion_leak_attack.py](../../../../challenges/c558_curve25519_cofactor8_torsion_leak_attack.py) |
| `C559` | SM2 / ECDSA cross-curve key reuse guard. | model | [c559_sm2_ecdsa_cross_curve_key_reuse.py](../../../../challenges/c559_sm2_ecdsa_cross_curve_key_reuse.py) |
| `C560` | Ed25519ph vs pure Ed25519 domain separation attack. | attack | [c560_ed25519ph_pure_domain_confusion_attack.py](../../../../challenges/c560_ed25519ph_pure_domain_confusion_attack.py) |
| `C561` | ECDSA r=0 / s=0 range-check omission attack. | attack | [c561_ecdsa_zero_r_s_check_omission_attack.py](../../../../challenges/c561_ecdsa_zero_r_s_check_omission_attack.py) |
| `C562` | Ed448 cofactor-4 torsion injection and signature verification. | attack | [c562_ed448_cofactor4_torsion_injection_attack.py](../../../../challenges/c562_ed448_cofactor4_torsion_injection_attack.py) |
| `C563` | ECDH point-at-infinity / all-zero public key rejection + RFC 7748 vector. | attack | [c563_ecdh_point_at_infinity_zero_attack.py](../../../../challenges/c563_ecdh_point_at_infinity_zero_attack.py) |
| `C564` | Schnorr MuSig rogue-key attack vs MuSig2 key-aggregation coefficients. | attack | [c564_schnorr_rogue_key_musig_attack.py](../../../../challenges/c564_schnorr_rogue_key_musig_attack.py) |
| `C594` | Bsgs Rho Crossover 48Bit (NECC03) | attack | [c594_bsgs_rho_crossover_48bit.py](../../../../challenges/c594_bsgs_rho_crossover_48bit.py) |
| `C595` | Pohlig Hellman 200Bit Smooth (NECC04) | attack | [c595_pohlig_hellman_200bit_smooth.py](../../../../challenges/c595_pohlig_hellman_200bit_smooth.py) |
| `C599` | Ecdsa Cross Curve K Reuse (NECC08) | attack | [c599_ecdsa_cross_curve_k_reuse.py](../../../../challenges/c599_ecdsa_cross_curve_k_reuse.py) |
| `C601` | Ecdsa Pubkey Recovery Parity Cache (NECC10) | attack | [c601_ecdsa_pubkey_recovery_parity_cache.py](../../../../challenges/c601_ecdsa_pubkey_recovery_parity_cache.py) |
| `C604` | Musig2 Partial Nonce Cancel (NECC13) | attack | [c604_musig2_partial_nonce_cancel.py](../../../../challenges/c604_musig2_partial_nonce_cancel.py) |
| `C608` | X448 Low Order Cofactor4 (NECC17) | attack | [c608_x448_low_order_cofactor4.py](../../../../challenges/c608_x448_low_order_cofactor4.py) |
| `C609` | Invalid-Curve ECDH Parameter Recovery Attack | attack | [c609_invalid_curve_param_recovery.py](../../../../challenges/c609_invalid_curve_param_recovery.py) |
| `C613` | Bn254 Subgroup Check Small Order (NECC22) | attack | [c613_bn254_subgroup_check_small_order.py](../../../../challenges/c613_bn254_subgroup_check_small_order.py) |
| `C614` | Bls Rogue Key No Pop (NECC23) | attack | [c614_bls_rogue_key_no_pop.py](../../../../challenges/c614_bls_rogue_key_no_pop.py) |
| `C616` | Ecdsa Batch Verify Weight Cancellation (NECC25) | attack | [c616_ecdsa_batch_verify_weight_cancellation.py](../../../../challenges/c616_ecdsa_batch_verify_weight_cancellation.py) |
| `C618` | X25519 Clamp Omission Key Recovery (NECC27) | attack | [c618_x25519_clamp_omission_key_recovery.py](../../../../challenges/c618_x25519_clamp_omission_key_recovery.py) |
| `C619` | Curve25519 Torsion Component Leak (NECC28) | attack | [c619_curve25519_torsion_component_leak.py](../../../../challenges/c619_curve25519_torsion_component_leak.py) |
| `C620` | Ecdh Static Key Reuse Cross Protocol (NECC29) | attack | [c620_ecdh_static_key_reuse_cross_protocol.py](../../../../challenges/c620_ecdh_static_key_reuse_cross_protocol.py) |

## hard (30)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C565` | ECDSA Nonce Reuse on P-256 and P-384 (1,000 pairs per curve + 1,000 negative controls). | attack | [c565_ecdsa_nonce_reuse.py](../../../../challenges/c565_ecdsa_nonce_reuse.py) |
| `C566` | Pohlig-Hellman Discrete Log on Smooth-Order Multiplicative Group (50 seeded trials). | attack | [c566_pohlig_hellman.py](../../../../challenges/c566_pohlig_hellman.py) |
| `C567` | Invalid-Curve Attack on ECDH (Weierstrass curve without point-on-curve validation). | attack | [c567_invalid_curve_ecdh.py](../../../../challenges/c567_invalid_curve_ecdh.py) |
| `C568` | ECDSA with Linear-Congruential (LCG) Nonces k_i = (a*k_{i-1} + c) mod n. | attack | [c568_ecdsa_lcg_nonces.py](../../../../challenges/c568_ecdsa_lcg_nonces.py) |
| `C569` | Diffie-Hellman Small-Subgroup Confinement Attack. | attack | [c569_dh_small_subgroup.py](../../../../challenges/c569_dh_small_subgroup.py) |
| `C570` | Schnorr Nonce-Reuse Key Recovery & Naive Multi-Sig Rogue-Key Attack. | attack | [c570_schnorr_rogue_key.py](../../../../challenges/c570_schnorr_rogue_key.py) |
| `C571` | Post-Quantum Hybrid KEM (X25519 + ML-KEM-768 via HKDF-SHA256). | attack | [c571_hybrid_x25519_mlkem.py](../../../../challenges/c571_hybrid_x25519_mlkem.py) |
| `C572` | Post-Quantum Hybrid Signature (Ed25519 + ML-DSA-65). | attack | [c572_hybrid_ed25519_mldsa.py](../../../../challenges/c572_hybrid_ed25519_mldsa.py) |
| `C573` | ECDSA P-256 Related-Nonce Key Recovery (k2 = k1 + delta) | attack | [c573_ecdsa_related_nonce_offset.py](../../../../challenges/c573_ecdsa_related_nonce_offset.py) |
| `C574` | ECDSA P-256 16-Bit Nonce (k < 65536) Single-Signature Key Recovery | attack | [c574_ecdsa_small_k_bruteforce.py](../../../../challenges/c574_ecdsa_small_k_bruteforce.py) |
| `C575` | Baby-Step Giant-Step (BSGS) O(sqrt(q)) Discrete-Log Attack | attack | [c575_bsgs_dlog_32bit.py](../../../../challenges/c575_bsgs_dlog_32bit.py) |
| `C576` | ECDSA Cross-User Nonce Reuse Attack | attack | [c576_ecdsa_cross_user_nonce_reuse.py](../../../../challenges/c576_ecdsa_cross_user_nonce_reuse.py) |
| `C577` | ElGamal Small-Order Generator (q = 257) Key Recovery | attack | [c577_elgamal_small_order_gen.py](../../../../challenges/c577_elgamal_small_order_gen.py) |
| `C578` | Classic DSA (Z_p*) Nonce-Reuse Private Key Recovery | attack | [c578_dsa_nonce_reuse_recovery.py](../../../../challenges/c578_dsa_nonce_reuse_recovery.py) |
| `C579` | ECDSA Single-Signature Partial-Nonce Suffix Search | attack | [c579_ecdsa_partial_nonce_search.py](../../../../challenges/c579_ecdsa_partial_nonce_search.py) |
| `C580` | Schnorr Signature Nonce-Reuse Private Key Recovery | attack | [c580_schnorr_nonce_reuse_recovery.py](../../../../challenges/c580_schnorr_nonce_reuse_recovery.py) |
| `C581` | Bitcoin SIGHASH_SINGLE Constant-Hash (0x01...00) Replay Forgery | attack | [c581_ecdsa_sighash_single_bug.py](../../../../challenges/c581_ecdsa_sighash_single_bug.py) |
| `C582` | ECDSA Public-Key Recovery Ambiguity (Missing Recovery ID `v`) | attack | [c582_ecdsa_pubkey_recovery_ambiguity.py](../../../../challenges/c582_ecdsa_pubkey_recovery_ambiguity.py) |
| `C583` | Diffie-Hellman Composite-Modulus CRT Discrete Log Reduction | attack | [c583_dh_composite_modulus_crt.py](../../../../challenges/c583_dh_composite_modulus_crt.py) |
| `C584` | ECDSA Cross-Domain Deterministic-Nonce Reuse Key Recovery | attack | [c584_ecdsa_cross_domain_k_reuse.py](../../../../challenges/c584_ecdsa_cross_domain_k_reuse.py) |
| `C585` | Ed25519 vs. Ed25519ph Domain-Separation Confusion | attack | [c585_ed25519ph_domain_confusion.py](../../../../challenges/c585_ed25519ph_domain_confusion.py) |
| `C586` | Ed25519 Cofactor (h = 8) Torsion-Component Signature Malleability | attack | [c586_ed25519_cofactor_malleability.py](../../../../challenges/c586_ed25519_cofactor_malleability.py) |
| `C587` | Psychic Signatures (CVE-2022-21449) — ECDSA (r=0, s=0) Bypass | attack | [c587_psychic_signatures_cve_2022_21449.py](../../../../challenges/c587_psychic_signatures_cve_2022_21449.py) |
| `C588` | Schnorr / EdDSA Batch-Verification Rogue Cancellation (Missing Random Weights) | attack | [c588_batch_verify_rogue_cancellation.py](../../../../challenges/c588_batch_verify_rogue_cancellation.py) |
| `C593` | Kangaroo Interval Dlp (NECC02) | attack | [c593_kangaroo_interval_dlp.py](../../../../challenges/c593_kangaroo_interval_dlp.py) |
| `C602` | Ecdsa Rfc6979 Fault Lattice (NECC11) | attack | [c602_ecdsa_rfc6979_fault_lattice.py](../../../../challenges/c602_ecdsa_rfc6979_fault_lattice.py) |
| `C610` | Twist Crt Multi Order (NECC19) | attack | [c610_twist_crt_multi_order.py](../../../../challenges/c610_twist_crt_multi_order.py) |
| `C611` | Dpa Scalar Mul Leakage Model (NECC20) | attack | [c611_dpa_scalar_mul_leakage_model.py](../../../../challenges/c611_dpa_scalar_mul_leakage_model.py) |
| `C612` | Secp256K1 Glv Fault (NECC21) | attack | [c612_secp256k1_glv_fault.py](../../../../challenges/c612_secp256k1_glv_fault.py) |
| `C615` | Pairing Miller Loop Fault (NECC24) | attack | [c615_pairing_miller_loop_fault.py](../../../../challenges/c615_pairing_miller_loop_fault.py) |

## advanced (7)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C589` | Bleichenbacher-Style Fourier / Bias Attack on ECDSA Nonces. | attack | [c589_bleichenbacher_fft_ecdsa.py](../../../../challenges/c589_bleichenbacher_fft_ecdsa.py) |
| `C590` | secp256k1 GLV endomorphism parameter verification. | model | [c590_secp256k1_glv_endomorphism_fault.py](../../../../challenges/c590_secp256k1_glv_endomorphism_fault.py) |
| `C592` | Pollard Rho Dp Parallel 60Bit (NECC01) | attack | [c592_pollard_rho_dp_parallel_60bit.py](../../../../challenges/c592_pollard_rho_dp_parallel_60bit.py) |
| `C596` | Ecdsa Hnp 4Bit Leakage Sweep (NECC05) | attack | [c596_ecdsa_hnp_4bit_leakage_sweep.py](../../../../challenges/c596_ecdsa_hnp_4bit_leakage_sweep.py) |
| `C597` | Ecdsa Bitlength Sidechannel Bayes Lll (NECC06) | attack | [c597_ecdsa_bitlength_sidechannel_bayes_lll.py](../../../../challenges/c597_ecdsa_bitlength_sidechannel_bayes_lll.py) |
| `C603` | Schnorr Ros Concurrent (NECC12) | attack | [c603_schnorr_ros_concurrent.py](../../../../challenges/c603_schnorr_ros_concurrent.py) |
| `C623` | Dlog Interval Leakage Hnp Binary (NECC32) | attack | [c623_dlog_interval_leakage_hnp_binary.py](../../../../challenges/c623_dlog_interval_leakage_hnp_binary.py) |

## extra (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C591` | SIDH Auxiliary Torsion-Point Hint Leakage (Castryck-Decru Model) | model | [c591_pqc_sidh_castryck_decru_torsion_hint_leak.py](../../../../challenges/c591_pqc_sidh_castryck_decru_torsion_hint_leak.py) |
| `C598` | Ecdsa Gamma Biased Nonce Fourier (NECC07) | attack | [c598_ecdsa_gamma_biased_nonce_fourier.py](../../../../challenges/c598_ecdsa_gamma_biased_nonce_fourier.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
