# Chapter 6 · `AEAD` — Authenticated encryption, sponge, and nonce misuse

**Volume I** · chapter 6 of 6 · block `AEAD` · `C248`–`C325` · 78 items

Domain as the registry defines it: Authenticated encryption, sponge, and nonce misuse.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/SYMMETRIC_AEAD_AND_HASH.md](../../../../docs/SYMMETRIC_AEAD_AND_HASH.md)

Tiers present: easy 4 · medium 60 · hard 13 · advanced 1

Tiers absent: extra

Kind: attack 41 · model 37

## easy (4)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C248` | C248 [MODEL]: Recursive SNARK Verifier Public-Input Limb Overflow. | model | [c248_recursive_snark_limb_overflow.py](../../../../challenges/c248_recursive_snark_limb_overflow.py) |
| `C319` | Tag Truncation Amplification (NAEAD11) | attack | [c319_tag_truncation_amplification.py](../../../../challenges/c319_tag_truncation_amplification.py) |
| `C320` | Aead Aad Omission Replay (NAEAD12) | attack | [c320_aead_aad_omission_replay.py](../../../../challenges/c320_aead_aad_omission_replay.py) |
| `C323` | Aead Rekey Counter Wrap (NAEAD15) | attack | [c323_aead_rekey_counter_wrap.py](../../../../challenges/c323_aead_rekey_counter_wrap.py) |

## medium (60)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C249` | AES-CTR Nonce-Reuse Keystream Recovery (Many-Time Pad). | attack | [c249_aes_ctr_nonce_reuse.py](../../../../challenges/c249_aes_ctr_nonce_reuse.py) |
| `C250` | AES-GCM Non-96-bit IV GHASH Collision Demo. | model | [c250_aes_gcm_non96_iv.py](../../../../challenges/c250_aes_gcm_non96_iv.py) |
| `C251` | ChaCha20 Stream-Cipher Nonce-Reuse Keystream Recovery (Two-Time Pad). | attack | [c251_chacha20_nonce_reuse.py](../../../../challenges/c251_chacha20_nonce_reuse.py) |
| `C252` | Nonce-Misuse-Resistant Synthetic-IV (SIV) AEAD Concept Demo. | attack | [c252_siv_nonce_misuse_resistant.py](../../../../challenges/c252_siv_nonce_misuse_resistant.py) |
| `C253` | ChaCha20-Poly1305 AAD Tampering & Tag-Corruption Rejection. | model | [c253_chacha20_aad_tag_integrity.py](../../../../challenges/c253_chacha20_aad_tag_integrity.py) |
| `C254` | AES-GCM Tag Truncation Blind Forgery | model | [c254_aes_gcm_tag_truncation.py](../../../../challenges/c254_aes_gcm_tag_truncation.py) |
| `C255` | AEAD Key Commitment (SHA-256 Key-Commitment Tag) | model | [c255_aead_key_commitment.py](../../../../challenges/c255_aead_key_commitment.py) |
| `C256` | AES-GCM Fixed/Zero-IV Deterministic Ciphertext Equality Leak | attack | [c256_aes_gcm_zero_iv_leak.py](../../../../challenges/c256_aes_gcm_zero_iv_leak.py) |
| `C257` | AES-GMAC (AAD-Only Authentication with Empty Plaintext) | model | [c257_aes_gmac_aad_only.py](../../../../challenges/c257_aes_gmac_aad_only.py) |
| `C258` | RFC 3394 AES Key Wrap Integrity & Tamper Rejection | model | [c258_aes_key_wrap_rfc3394.py](../../../../challenges/c258_aes_key_wrap_rfc3394.py) |
| `C259` | Standalone Poly1305 One-Time MAC Integrity & Tamper Rejection | model | [c259_poly1305_mac_standalone.py](../../../../challenges/c259_poly1305_mac_standalone.py) |
| `C260` | RFC 5649 AES Key Wrap with Padding (Non-Aligned Key Lengths) | model | [c260_aes_key_wrap_with_padding.py](../../../../challenges/c260_aes_key_wrap_with_padding.py) |
| `C261` | RFC 3610 AES-256-CCM Authenticated Encryption | attack | [c261_aes_ccm_aead.py](../../../../challenges/c261_aes_ccm_aead.py) |
| `C262` | RFC 8452 AES-256-GCM-SIV Nonce-Misuse Resistance | model | [c262_aes_gcmsiv_nonce_misuse.py](../../../../challenges/c262_aes_gcmsiv_nonce_misuse.py) |
| `C263` | RFC 7253 AES-256-OCB3 Authenticated Encryption | attack | [c263_aes_ocb3_aead.py](../../../../challenges/c263_aes_ocb3_aead.py) |
| `C264` | AES-GCM Nonce-Reuse Keystream Recovery vs AES-GCM-SIV Resistance | attack | [c264_aes_gcm_siv_vs_gcm_nonce_reuse.py](../../../../challenges/c264_aes_gcm_siv_vs_gcm_nonce_reuse.py) |
| `C265` | Poly1305 One-Time Key Reuse MAC Forgery | model | [c265_chacha20_poly1305_poly_key_reuse.py](../../../../challenges/c265_chacha20_poly1305_poly_key_reuse.py) |
| `C266` | AES-CTR Small-Counter (8-bit) Wraparound Keystream Reuse | attack | [c266_aes_ctr_counter_wrap_reuse.py](../../../../challenges/c266_aes_ctr_counter_wrap_reuse.py) |
| `C267` | AES-GCM Zero GHASH Subkey (H = 0) Universal Tag Forgery | attack | [c267_aes_gcm_zero_ghash_key_forgery.py](../../../../challenges/c267_aes_gcm_zero_ghash_key_forgery.py) |
| `C268` | Dilithium / ML-DSA Masking-Nonce Reuse Secret-Key Recovery | model | [c268_mldsa_nonce_reuse_recovery.py](../../../../challenges/c268_mldsa_nonce_reuse_recovery.py) |
| `C269` | AES-GCM Forbidden Attack — Exact GF(2^128) GHASH Key Recovery | model | [c269_aes_gcm_gf2_128_root_recovery.py](../../../../challenges/c269_aes_gcm_gf2_128_root_recovery.py) |
| `C270` | AEAD Multi-Key Partitioning-Oracle Key Recovery (Len-Grubbs-Ristenpart'21) | model | [c270_aead_partitioning_oracle.py](../../../../challenges/c270_aead_partitioning_oracle.py) |
| `C271` | Streaming AEAD Chunk Reordering & Truncation vs. STREAM AAD Binding | model | [c271_aead_stream_reorder_truncation.py](../../../../challenges/c271_aead_stream_reorder_truncation.py) |
| `C272` | AEAD Transport 16-Bit Sequence-Counter Nonce Wrap-Around vs. Rekey Limit | model | [c272_aead_counter_wrap_rekey.py](../../../../challenges/c272_aead_counter_wrap_rekey.py) |
| `C273` | AEAD Tag-Truncation Forgery Amplification (12-Bit Tag vs. 128-Bit Tag) | model | [c273_aead_tag_truncation_amp.py](../../../../challenges/c273_aead_tag_truncation_amp.py) |
| `C274` | AES-XTS Disk-Encryption Tweak-Reuse Block-Swapping Malleability vs. AEAD | model | [c274_aes_xts_sector_swap_malleability.py](../../../../challenges/c274_aes_xts_sector_swap_malleability.py) |
| `C275` | Bidirectional AEAD Shared-Key Counter Nonce Clash vs. Directional HKDF | model | [c275_bidirectional_aead_nonce_clash.py](../../../../challenges/c275_bidirectional_aead_nonce_clash.py) |
| `C276` | AEAD Unauthenticated Associated-Data (AAD) Omission Cross-Tenant Replay | model | [c276_aead_aad_omission_replay.py](../../../../challenges/c276_aead_aad_omission_replay.py) |
| `C277` | AES-GCM Arbitrary Tag Forgery After Nonce-Reuse GHASH Key (`H`) Recovery | model | [c277_aes_gcm_forged_tag_from_h.py](../../../../challenges/c277_aes_gcm_forged_tag_from_h.py) |
| `C278` | Multi-Message AEAD Nonce-Reuse Keystream Crib-Dragging Recovery | model | [c278_aead_multimsg_crib_drag.py](../../../../challenges/c278_aead_multimsg_crib_drag.py) |
| `C279` | AES-GCM-SIV / POLYVAL Auth-Key Reuse Forgery | model | [c279_aes_gcm_siv_polyval_key_reuse_forgery.py](../../../../challenges/c279_aes_gcm_siv_polyval_key_reuse_forgery.py) |
| `C280` | AES-OCB2 Minimal-Block Forgery (Inoue-Minematsu Attack) | model | [c280_aes_ocb2_minimal_block_forgery.py](../../../../challenges/c280_aes_ocb2_minimal_block_forgery.py) |
| `C281` | AEAD Key-Committing Failure ("Invisible Salamanders") | model | [c281_chacha20_poly1305_invisible_salamanders.py](../../../../challenges/c281_chacha20_poly1305_invisible_salamanders.py) |
| `C282` | Ascon / Duplex-Sponge AEAD Nonce-Reuse Keystream Leak | model | [c282_acorn_ascon_nonce_misuse_state_recovery.py](../../../../challenges/c282_acorn_ascon_nonce_misuse_state_recovery.py) |
| `C283` | Truncated AES-GCM Tag Forgery (Ferguson's Attack Principle) | model | [c283_aes_gcm_short_tag_truncation_forgery.py](../../../../challenges/c283_aes_gcm_short_tag_truncation_forgery.py) |
| `C284` | Disk Encryption AES-XTS Snapshot-Diff Block-Splicing Malleability | model | [c284_aes_xts_sector_tweak_reuse_malleability.py](../../../../challenges/c284_aes_xts_sector_tweak_reuse_malleability.py) |
| `C285` | RFC 8439 Poly1305 Unclamped Key-Forging vs Clamped Key Control | attack | [c285_chacha20_poly1305_r_clamp_verification.py](../../../../challenges/c285_chacha20_poly1305_r_clamp_verification.py) |
| `C286` | MACsec (802.1AE) 32-Bit Packet-Number Exhaustion Without XPN/SAK Rotation | model | [c286_macsec_pn_exhaustion_sak_rotation.py](../../../../challenges/c286_macsec_pn_exhaustion_sak_rotation.py) |
| `C287` | Recursive SNARK "Frozen Heart" Fiat-Shamir Missing Public-Input Absorption | model | [c287_zk_recursive_snark_frozen_heart_fiat_shamir.py](../../../../challenges/c287_zk_recursive_snark_frozen_heart_fiat_shamir.py) |
| `C288` | Project Wycheproof Real-Library Conformance — AES-GCM Edge Cases | model | [c288_wycheproof_aes_gcm_edge_cases.py](../../../../challenges/c288_wycheproof_aes_gcm_edge_cases.py) |
| `C289` | Project Wycheproof Real-Library Conformance — ChaCha20-Poly1305 RFC 8439 | model | [c289_wycheproof_chacha20_poly1305_rfc8439.py](../../../../challenges/c289_wycheproof_chacha20_poly1305_rfc8439.py) |
| `C290` | Wycheproof AES-128-CCM Conformance & Tag Rejection | model | [c290_wycheproof_aes_ccm_conformance.py](../../../../challenges/c290_wycheproof_aes_ccm_conformance.py) |
| `C291` | Wycheproof AES-128-OCB3 Conformance & Tag Rejection | model | [c291_wycheproof_aes_ocb3_conformance.py](../../../../challenges/c291_wycheproof_aes_ocb3_conformance.py) |
| `C292` | Wycheproof AES-256-GCM-SIV Conformance & Tag Rejection | model | [c292_wycheproof_aes_gcmsiv_conformance.py](../../../../challenges/c292_wycheproof_aes_gcmsiv_conformance.py) |
| `C293` | RFC 3394 AES-128 Key Wrap Official Vector Conformance | model | [c293_rfc3394_aes_keywrap_conformance.py](../../../../challenges/c293_rfc3394_aes_keywrap_conformance.py) |
| `C294` | C294 [MODEL]: HPKE (RFC 9180) Encryption Context, Vector Conformance & Seq Overflow Guard. | model | [c294_hpke_nonce_reuse_export.py](../../../../challenges/c294_hpke_nonce_reuse_export.py) |
| `C295` | AEAD Invisible Salamanders key-commitment failure attack. | attack | [c295_aead_invisible_salamanders_key_commit_attack.py](../../../../challenges/c295_aead_invisible_salamanders_key_commit_attack.py) |
| `C296` | AES-GCM nonce-reuse XOR leak vs AES-GCM-SIV synthetic nonce guard. | attack | [c296_aes_gcm_siv_nonce_misuse_ghash_attack.py](../../../../challenges/c296_aes_gcm_siv_nonce_misuse_ghash_attack.py) |
| `C297` | AES-XTS sector tweak reuse attack. | attack | [c297_aes_xts_sector_tweak_reuse_attack.py](../../../../challenges/c297_aes_xts_sector_tweak_reuse_attack.py) |
| `C298` | Poly1305 final (a + s) mod 2^128 carry-wrap bug + RFC 8439 vector. | attack | [c298_poly1305_s_carry_wrap_attack.py](../../../../challenges/c298_poly1305_s_carry_wrap_attack.py) |
| `C299` | Ascon sponge nonce-misuse keystream XOR leak attack. | attack | [c299_ascon_sponge_nonce_misuse_state_attack.py](../../../../challenges/c299_ascon_sponge_nonce_misuse_state_attack.py) |
| `C309` | Gcm Multiblock Forgery From H (NAEAD01) | attack | [c309_gcm_multiblock_forgery_from_h.py](../../../../challenges/c309_gcm_multiblock_forgery_from_h.py) |
| `C310` | Gcm Non96 Iv Collision (NAEAD02) | attack | [c310_gcm_non96_iv_collision.py](../../../../challenges/c310_gcm_non96_iv_collision.py) |
| `C312` | Ccm Counter Overflow Reuse (NAEAD04) | attack | [c312_ccm_counter_overflow_reuse.py](../../../../challenges/c312_ccm_counter_overflow_reuse.py) |
| `C313` | Ocb3 Offset Collision Forgery (NAEAD05) | attack | [c313_ocb3_offset_collision_forgery.py](../../../../challenges/c313_ocb3_offset_collision_forgery.py) |
| `C314` | Aes Xts Sector Tweak Reuse (NAEAD06) | attack | [c314_aes_xts_sector_tweak_reuse.py](../../../../challenges/c314_aes_xts_sector_tweak_reuse.py) |
| `C318` | Sponge Mac State Continuation (NAEAD10) | attack | [c318_sponge_mac_state_continuation.py](../../../../challenges/c318_sponge_mac_state_continuation.py) |
| `C321` | Aead Stream Reorder Truncation (NAEAD13) | attack | [c321_aead_stream_reorder_truncation.py](../../../../challenges/c321_aead_stream_reorder_truncation.py) |
| `C322` | Key Commitment Multi Key Confusion (NAEAD14) | attack | [c322_key_commitment_multi_key_confusion.py](../../../../challenges/c322_key_commitment_multi_key_confusion.py) |
| `C325` | Poly1305 Poly Key Reuse Gcm (NAEAD17) | attack | [c325_poly1305_poly_key_reuse_gcm.py](../../../../challenges/c325_poly1305_poly_key_reuse_gcm.py) |

## hard (13)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C300` | AES-GCM Nonce-Reuse (Joux's Forbidden Attack). | attack | [c300_aes_gcm_nonce_reuse.py](../../../../challenges/c300_aes_gcm_nonce_reuse.py) |
| `C301` | ChaCha20-Poly1305 Nonce-Reuse Poly1305 Key Recovery & Forgery. | attack | [c301_chacha20_poly1305_nonce_reuse.py](../../../../challenges/c301_chacha20_poly1305_nonce_reuse.py) |
| `C302` | AES-GCM Forbidden-Attack Multi-Block + Non-Empty AAD Forgery. | attack | [c302_aes_gcm_multiblock_aad.py](../../../../challenges/c302_aes_gcm_multiblock_aad.py) |
| `C303` | AES-GCM Short (20-bit) Nonce Birthday Collision & Keystream Recovery | attack | [c303_aes_gcm_short_nonce_collision.py](../../../../challenges/c303_aes_gcm_short_nonce_collision.py) |
| `C304` | AEAD Key-Commitment (Invisible Salamander) vs. Committing Tag Binding | attack | [c304_aead_invisible_salamander_commitment.py](../../../../challenges/c304_aead_invisible_salamander_commitment.py) |
| `C305` | Unpadded Sponge-Hash MAC State-Continuation Forgery vs. Keyed BLAKE2b | attack | [c305_sponge_mac_state_continuation.py](../../../../challenges/c305_sponge_mac_state_continuation.py) |
| `C306` | AES-CBC-R — Arbitrary Ciphertext Forgery via Padding Oracle | attack | [c306_aes_cbcr_arbitrary_forgery.py](../../../../challenges/c306_aes_cbcr_arbitrary_forgery.py) |
| `C307` | AES-128 2-Round Structural Zero-Difference (Impossible-Differential) Distinguisher | attack | [c307_aes128_2r_structural_diff.py](../../../../challenges/c307_aes128_2r_structural_diff.py) |
| `C308` | 2-of-3 FROST (RFC 9591) Nonce-Reuse Key Recovery & Fresh-Nonce Control. | attack | [c308_frost_nonce_reuse.py](../../../../challenges/c308_frost_nonce_reuse.py) |
| `C311` | Gcm Siv Polyval Key Reuse (NAEAD03) | attack | [c311_gcm_siv_polyval_key_reuse.py](../../../../challenges/c311_gcm_siv_polyval_key_reuse.py) |
| `C315` | Aead Partitioning Oracle Key Recovery (NAEAD07) | attack | [c315_aead_partitioning_oracle_key_recovery.py](../../../../challenges/c315_aead_partitioning_oracle_key_recovery.py) |
| `C316` | Invisible Salamander Commitment Break (NAEAD08) | attack | [c316_invisible_salamander_commitment_break.py](../../../../challenges/c316_invisible_salamander_commitment_break.py) |
| `C324` | Siv Nonce Misuse Resistance Test (NAEAD16) | attack | [c324_siv_nonce_misuse_resistance_test.py](../../../../challenges/c324_siv_nonce_misuse_resistance_test.py) |

## advanced (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C317` | Ascon Nonce Misuse State Recovery (NAEAD09) | attack | [c317_ascon_nonce_misuse_state_recovery.py](../../../../challenges/c317_ascon_nonce_misuse_state_recovery.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
