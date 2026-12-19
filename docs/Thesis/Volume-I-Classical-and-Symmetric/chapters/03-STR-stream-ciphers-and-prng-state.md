# Chapter 3 · `STR` — Stream ciphers, ARX, and PRNG state recovery

**Volume I** · chapter 3 of 6 · block `STR` · `C89`–`C124` · 36 items

Domain as the registry defines it: Stream ciphers, ARX, and PRNG state recovery.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/SYMMETRIC_AEAD_AND_HASH.md](../../../../docs/SYMMETRIC_AEAD_AND_HASH.md)

Tiers present: easy 3 · medium 15 · hard 12 · advanced 5 · extra 1

Tiers absent: none

Kind: attack 25 · model 11

## easy (3)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C89` | C89 [MODEL]: ERC-4337 Account-Abstraction UserOp Paymaster Signature-Malleability Guard. | model | [c89_erc4337_paymaster_malleability_guard.py](../../../../challenges/c89_erc4337_paymaster_malleability_guard.py) |
| `C90` | C90 [MODEL]: ERC-4337 EntryPoint `validAfter` / `validUntil` Time-Range Guard. | model | [c90_erc4337_valid_until_after_guard.py](../../../../challenges/c90_erc4337_valid_until_after_guard.py) |
| `C122` | Zuc128 Fsm Differential (NSTR14) | attack | [c122_zuc128_fsm_differential.py](../../../../challenges/c122_zuc128_fsm_differential.py) |

## medium (15)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C91` | MT19937 State Cloning (Weak Randomness, 100/100 future outputs predicted). | attack | [c91_mt19937_clone.py](../../../../challenges/c91_mt19937_clone.py) |
| `C92` | RC4 Mantin-Shamir Second-Byte Zero Bias Attack | model | [c92_rc4_second_byte_bias.py](../../../../challenges/c92_rc4_second_byte_bias.py) |
| `C93` | Two-Time-Pad (OTP Key Reuse) Automated Crib-Dragging Attack | model | [c93_otp_crib_drag_recovery.py](../../../../challenges/c93_otp_crib_drag_recovery.py) |
| `C94` | ChaCha20 Overlapping Block-Counter Keystream Reuse | attack | [c94_chacha20_counter_overlap_reuse.py](../../../../challenges/c94_chacha20_counter_overlap_reuse.py) |
| `C95` | ChaCha20 Reduced-Round (2-Round) ARX Differential Distinguisher | model | [c95_chacha20_2round_diff.py](../../../../challenges/c95_chacha20_2round_diff.py) |
| `C96` | Reduced-Round Salsa20/2 Differential Bias Distinguisher | model | [c96_salsa20_differential_bias_3round_distinguisher.py](../../../../challenges/c96_salsa20_differential_bias_3round_distinguisher.py) |
| `C97` | Berlekamp-Massey Exact LFSR Synthesis & Keystream Prediction | model | [c97_berlekamp_massey_lfsr_keystream_recovery.py](../../../../challenges/c97_berlekamp_massey_lfsr_keystream_recovery.py) |
| `C98` | RC4 Mantin-Shamir Second-Byte Bias Distinguisher (P(Z_2=0) ~ 2/256) | model | [c98_rc4_fluhrer_mantin_shamir_key_bias.py](../../../../challenges/c98_rc4_fluhrer_mantin_shamir_key_bias.py) |
| `C99` | Dual_EC_DRBG Kleptographic Backdoor (`P = e * Q`) State Recovery | model | [c99_dual_ec_drbg_backdoor_state_recovery.py](../../../../challenges/c99_dual_ec_drbg_backdoor_state_recovery.py) |
| `C100` | ERC-4337 Paymaster domain-separated UserOperation ECDSA verification. | model | [c100_erc4337_paymaster_domain_guard.py](../../../../challenges/c100_erc4337_paymaster_domain_guard.py) |
| `C101` | CSPRNG fork/PID-seeded state prediction attack. | attack | [c101_csprng_fork_pid_prediction_attack.py](../../../../challenges/c101_csprng_fork_pid_prediction_attack.py) |
| `C102` | ChaCha20-Poly1305 nonce-reuse XOR keystream leak attack. | attack | [c102_chacha20_nonce_reuse_xor_stream_attack.py](../../../../challenges/c102_chacha20_nonce_reuse_xor_stream_attack.py) |
| `C118` | A5 2 Ciphertext Only Break (NSTR10) | attack | [c118_a5_2_ciphertext_only_break.py](../../../../challenges/c118_a5_2_ciphertext_only_break.py) |
| `C121` | Filter Generator Correlation Walsh (NSTR13) | attack | [c121_filter_generator_correlation_walsh.py](../../../../challenges/c121_filter_generator_correlation_walsh.py) |
| `C123` | Shrinking Generator State Recovery (NSTR15) | attack | [c123_shrinking_generator_state_recovery.py](../../../../challenges/c123_shrinking_generator_state_recovery.py) |

## hard (12)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C103` | Truncated 48-Bit LCG (java.util.Random-Style) State Recovery | attack | [c103_truncated_lcg_crack.py](../../../../challenges/c103_truncated_lcg_crack.py) |
| `C104` | Repeating-Key XOR / Vigenere Cryptanalysis (Cryptopals #6) | attack | [c104_repeating_key_xor_crack.py](../../../../challenges/c104_repeating_key_xor_crack.py) |
| `C105` | Xorshift32 Bijective State Inversion Attack | attack | [c105_xorshift32_state_inversion.py](../../../../challenges/c105_xorshift32_state_inversion.py) |
| `C106` | LFSR Stream Cipher Break via Berlekamp-Massey Algorithm | attack | [c106_lfsr_berlekamp_massey.py](../../../../challenges/c106_lfsr_berlekamp_massey.py) |
| `C107` | RC4 Fluhrer-Mantin-Shamir (FMS) Weak-IV Key-Byte Recovery | attack | [c107_rc4_weak_iv_fms_bias.py](../../../../challenges/c107_rc4_weak_iv_fms_bias.py) |
| `C110` | Rc4 Nomore Cookie Recovery (NSTR02) | attack | [c110_rc4_nomore_cookie_recovery.py](../../../../challenges/c110_rc4_nomore_cookie_recovery.py) |
| `C112` | Chacha20 Rotational Xor Distinguisher (NSTR04) | attack | [c112_chacha20_rotational_xor_distinguisher.py](../../../../challenges/c112_chacha20_rotational_xor_distinguisher.py) |
| `C114` | Salsa Chacha Differential Linear (NSTR06) | attack | [c114_salsa_chacha_differential_linear.py](../../../../challenges/c114_salsa_chacha_differential_linear.py) |
| `C116` | Grain128A Correlation Attack (NSTR08) | attack | [c116_grain128a_correlation_attack.py](../../../../challenges/c116_grain128a_correlation_attack.py) |
| `C119` | Mt19937 Truncated Output Recovery (NSTR11) | attack | [c119_mt19937_truncated_output_recovery.py](../../../../challenges/c119_mt19937_truncated_output_recovery.py) |
| `C120` | Pcg Xoshiro State Recovery Smt (NSTR12) | attack | [c120_pcg_xoshiro_state_recovery_smt.py](../../../../challenges/c120_pcg_xoshiro_state_recovery_smt.py) |
| `C124` | Dual Ec Drbg State Recovery (NSTR16) | attack | [c124_dual_ec_drbg_state_recovery.py](../../../../challenges/c124_dual_ec_drbg_state_recovery.py) |

## advanced (5)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C109` | Rc4 Systematic Bias Key Recovery (NSTR01) | attack | [c109_rc4_systematic_bias_key_recovery.py](../../../../challenges/c109_rc4_systematic_bias_key_recovery.py) |
| `C111` | Chacha20 3Round Pnb Key Recovery (NSTR03) | attack | [c111_chacha20_3round_pnb_key_recovery.py](../../../../challenges/c111_chacha20_3round_pnb_key_recovery.py) |
| `C113` | Salsa20 Pnb Key Recovery (NSTR05) | attack | [c113_salsa20_pnb_key_recovery.py](../../../../challenges/c113_salsa20_pnb_key_recovery.py) |
| `C115` | Trivium Cube Attack Iv Recovery (NSTR07) | attack | [c115_trivium_cube_attack_iv_recovery.py](../../../../challenges/c115_trivium_cube_attack_iv_recovery.py) |
| `C117` | A5 1 Tmto State Recovery (NSTR09) | attack | [c117_a5_1_tmto_state_recovery.py](../../../../challenges/c117_a5_1_tmto_state_recovery.py) |

## extra (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C108` | ERC-4626 first-depositor vault share inflation attack. | model | [c108_erc4626_first_depositor_inflation.py](../../../../challenges/c108_erc4626_first_depositor_inflation.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
