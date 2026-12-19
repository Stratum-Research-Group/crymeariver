# Chapter 4 · `HW` — Faults, glitching, probing, hardware key extraction

**Volume IV** · chapter 4 of 6 · block `HW` · `C1118`–`C1147` · 30 items

Domain as the registry defines it: Faults, glitching, probing, hardware key extraction.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/HARDWARE_AND_SIDECHANNELS.md](../../../../docs/HARDWARE_AND_SIDECHANNELS.md)

Tiers present: medium 4 · hard 3 · advanced 21 · extra 2

Tiers absent: easy

Kind: attack 16 · model 14

## medium (4)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1118` | EMV Chip-and-PIN No-CVM Downgrade / PIN-Verify MitM Spoofing | attack | [c1118_smartcard_emv_pin_verify_mitm_bypass.py](../../../../challenges/c1118_smartcard_emv_pin_verify_mitm_bypass.py) |
| `C1119` | AMD SEV-SNP Cipherleaks Deterministic Ciphertext Equality Side-Channel | model | [c1119_hw_tee_cipherleaks_deterministic_aes_xts_leak.py](../../../../challenges/c1119_hw_tee_cipherleaks_deterministic_aes_xts_leak.py) |
| `C1120` | FIPS 140-3 HSM Physical Tamper Zeroization Invariant | model | [c1120_hsm_zeroize_tamper_mesh_key_destruction.py](../../../../challenges/c1120_hsm_zeroize_tamper_mesh_key_destruction.py) |
| `C1147` | EMFI AES Key-Schedule Rcon Round-9 Fault Recovery Attack | attack | [c1147_emfi_aes_rcon_round9_recovery.py](../../../../challenges/c1147_emfi_aes_rcon_round9_recovery.py) |

## hard (3)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1121` | OPAQUE / OPRF Unblinded Client Offline Dictionary & Linkability | attack | [c1121_opaque_pake_unmasked_oprf_offline_dict.py](../../../../challenges/c1121_opaque_pake_unmasked_oprf_offline_dict.py) |
| `C1144` | AES-128 Round-8 Differential Fault Analysis (DFA) Key Recovery | attack | [c1144_aes128_dfa_round8_single_fault.py](../../../../challenges/c1144_aes128_dfa_round8_single_fault.py) |
| `C1145` | RSA-CRT Bellcore Voltage-Glitch Fault Recovery Attack | attack | [c1145_rsa_crt_voltage_glitch_recovery.py](../../../../challenges/c1145_rsa_crt_voltage_glitch_recovery.py) |

## advanced (21)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1122` | Bellcore / CRT Fault Attack on 2048-bit RSA-CRT (1,000 signatures) | attack | [c1122_crt_fault.py](../../../../challenges/c1122_crt_fault.py) |
| `C1123` | Native C++20 RSA-CRT Fault Guard & OpenMP Batched ModExp Verification. | attack | [c1123_crt_fault_native_guard.py](../../../../challenges/c1123_crt_fault_native_guard.py) |
| `C1124` | RSA-CRT Unguarded Fault Recovery vs Native C++20 Guarded Verification. | attack | [c1124_crt_fault_vs_native.py](../../../../challenges/c1124_crt_fault_vs_native.py) |
| `C1125` | RSA-CRT Fault Attack with Unknown Message (s vs. Faulty s') | model | [c1125_rsa_crt_fault_unknown_msg.py](../../../../challenges/c1125_rsa_crt_fault_unknown_msg.py) |
| `C1126` | RSA-PSS Zero-Salt Deterministic-EM CRT Fault vs. Randomized Salt (sLen=32) | model | [c1126_rsa_pss_zero_salt_fault.py](../../../../challenges/c1126_rsa_pss_zero_salt_fault.py) |
| `C1127` | ECDH-PSI Static-Key Membership Probing Attack | model | [c1127_psi_ecdh_malicious_client_set_probing.py](../../../../challenges/c1127_psi_ecdh_malicious_client_set_probing.py) |
| `C1128` | Flipping ONE Single Bit in RAM Factors a Full RSA Key (Bellcore CRT Fault) | model | [c1128_bellcore_single_bit_fault_factors_rsa.py](../../../../challenges/c1128_bellcore_single_bit_fault_factors_rsa.py) |
| `C1129` | AES Differential Fault Analysis (Piret-Quisquater Last-Round Fault) | model | [c1129_hw_aes_dfa_piret_quisquater_last_round_fault.py](../../../../challenges/c1129_hw_aes_dfa_piret_quisquater_last_round_fault.py) |
| `C1130` | Ed25519 Deterministic-Nonce Fault Attack (Romailler-Pelissier) | model | [c1130_hw_ed25519_deterministic_nonce_fault_recovery.py](../../../../challenges/c1130_hw_ed25519_deterministic_nonce_fault_recovery.py) |
| `C1131` | Masked Hardware Gadget Glitch-Extended Probing Leak | model | [c1131_hw_masked_b2a_glitch_probing_leak.py](../../../../challenges/c1131_hw_masked_b2a_glitch_probing_leak.py) |
| `C1132` | 2nd-Order Correlation Power Analysis (CPA) Against 1st-Order Masking | model | [c1132_hw_second_order_cpa_masked_aes_sbox.py](../../../../challenges/c1132_hw_second_order_cpa_masked_aes_sbox.py) |
| `C1133` | Combined Masked AES Mask-Latch Glitch + 1st-Order CPA Key Recovery. | attack | [c1133_aes_masked_glitch_cpa.py](../../../../challenges/c1133_aes_masked_glitch_cpa.py) |
| `C1134` | SLH-DSA / SPHINCS+ Faulted WOTS+ Chain Grafting Forgery vs Self-Verify Control. | attack | [c1134_slh_dsa_wots_fault.py](../../../../challenges/c1134_slh_dsa_wots_fault.py) |
| `C1135` | 2nd-Order DPA (Centered-Product 2O-CPA) on 1st-Order Masked AES vs 3-Share Control. | attack | [c1135_dpa_second_order_mask_leak.py](../../../../challenges/c1135_dpa_second_order_mask_leak.py) |
| `C1136` | C1136 [MODEL]: Hardware Clock-Glitch Dual-Rail Counter Redundancy Guard. | model | [c1136_hw_clock_glitch_dual_rail_guard.py](../../../../challenges/c1136_hw_clock_glitch_dual_rail_guard.py) |
| `C1137` | C1137 [MODEL]: Hardware Laser Fault-Injection Redundant-Execution Guard. | model | [c1137_hw_laser_fi_redundant_verify_guard.py](../../../../challenges/c1137_hw_laser_fi_redundant_verify_guard.py) |
| `C1138` | RSA-CRT signing with Bellcore fault-attack verification. | model | [c1138_rowhammer_rsa_crt_fault_guard.py](../../../../challenges/c1138_rowhammer_rsa_crt_fault_guard.py) |
| `C1139` | Voltage-glitch AES-GCM tag comparison bypass attack. | attack | [c1139_voltage_glitch_gcm_tag_attack.py](../../../../challenges/c1139_voltage_glitch_gcm_tag_attack.py) |
| `C1140` | EMFI AES Round-9 Differential Fault Analysis (DFA) attack. | attack | [c1140_emfi_aes_rcon_round9_key_recovery_attack.py](../../../../challenges/c1140_emfi_aes_rcon_round9_key_recovery_attack.py) |
| `C1141` | JTAG/SWD debug-fuse glitch unlock vs redundant-read voting guard. | model | [c1141_jtag_swd_fuse_glitch_unlock.py](../../../../challenges/c1141_jtag_swd_fuse_glitch_unlock.py) |
| `C1146` | Second-Order CPA on First-Order Boolean-Masked AES | attack | [c1146_masked_aes_second_order_cpa.py](../../../../challenges/c1146_masked_aes_second_order_cpa.py) |

## extra (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1142` | RFC 6979 Deterministic Nonce Glitch Fault Injection vs. Hedged Signing | attack | [c1142_rfc6979_glitch_fault.py](../../../../challenges/c1142_rfc6979_glitch_fault.py) |
| `C1143` | RSA-2048 CRT Bellcore Laser Fault Attack & Verify-After-Sign Countermeasure. | attack | [c1143_rsa_crt_laser_fault_verify.py](../../../../challenges/c1143_rsa_crt_laser_fault_verify.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
