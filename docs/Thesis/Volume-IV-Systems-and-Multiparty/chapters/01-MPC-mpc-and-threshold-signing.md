# Chapter 1 · `MPC` — MPC, threshold signing, secret sharing, VDF, accumulators

**Volume IV** · chapter 1 of 6 · block `MPC` · `C880`–`C946` · 67 items

Domain as the registry defines it: MPC, threshold signing, secret sharing, VDF, accumulators.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/MPC_THRESHOLD_FHE.md](../../../../docs/MPC_THRESHOLD_FHE.md)

Tiers present: easy 7 · medium 50 · hard 8 · advanced 2

Tiers absent: extra

Kind: attack 67 · model 0

## easy (7)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C880` | Garbled Circuits Free-XOR Delta LSB == 0 Leak | attack | [c880_garbled_circuits_free_xor_delta_lsb.py](../../../../challenges/c880_garbled_circuits_free_xor_delta_lsb.py) |
| `C881` | Proactive Secret Sharing Refresh Non-Zero Constant Term | attack | [c881_secret_sharing_proactive_refresh_zero_poly.py](../../../../challenges/c881_secret_sharing_proactive_refresh_zero_poly.py) |
| `C882` | MPC PSI-CA Malicious Receiver Duplicate/Size Probe | attack | [c882_mpc_psi_ca_malicious_receiver_size_probe.py](../../../../challenges/c882_mpc_psi_ca_malicious_receiver_size_probe.py) |
| `C883` | MPC Beaver Triple Reuse Secret-Input Leak | attack | [c883_mpc_beaver_triple_reuse_leak.py](../../../../challenges/c883_mpc_beaver_triple_reuse_leak.py) |
| `C884` | Threshold EdDSA / FROST Abort-Biasing Attack | attack | [c884_threshold_eddsa_abort_bias.py](../../../../challenges/c884_threshold_eddsa_abort_bias.py) |
| `C885` | DKG Proof-of-Possession (PoP) Rogue-Key Attack | attack | [c885_dkg_pop_rogue_key.py](../../../../challenges/c885_dkg_pop_rogue_key.py) |
| `C940` | Shamir Share-Substitution Cheating (Tompa-Woll) | attack | [c940_shamir_share_substitution_cheating.py](../../../../challenges/c940_shamir_share_substitution_cheating.py) |

## medium (50)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C886` | Shamir vs Feldman VSS Invalid-Share Detection | attack | [c886_shamir_feldman_vss.py](../../../../challenges/c886_shamir_feldman_vss.py) |
| `C887` | Shamir Secret Sharing Biased/Zero High-Order Coefficient | attack | [c887_shamir_biased_coeff.py](../../../../challenges/c887_shamir_biased_coeff.py) |
| `C888` | ElGamal Multiplicative Malleability Attack | attack | [c888_elgamal_malleability_reuse.py](../../../../challenges/c888_elgamal_malleability_reuse.py) |
| `C889` | Paillier Additive Homomorphic Malleability | attack | [c889_paillier_malleability.py](../../../../challenges/c889_paillier_malleability.py) |
| `C890` | Shamir Share Refresh Non-Zero Constant Term | attack | [c890_shamir_share_refresh.py](../../../../challenges/c890_shamir_share_refresh.py) |
| `C891` | Shamir (t, n) Threshold Boundary Reconstruction | attack | [c891_shamir_threshold_boundary.py](../../../../challenges/c891_shamir_threshold_boundary.py) |
| `C892` | Shamir Tompa-Woll Cheating Attack | attack | [c892_shamir_tompa_woll_cheating.py](../../../../challenges/c892_shamir_tompa_woll_cheating.py) |
| `C893` | Paillier E-Voting Ballot Stuffing (Missing {0, 1} ZK Proof) | attack | [c893_paillier_evoting_ballot_stuffing.py](../../../../challenges/c893_paillier_evoting_ballot_stuffing.py) |
| `C894` | MuSig1 Concurrent k-Sum vs MuSig2 Nonce Binding | attack | [c894_musig1_ksum_vs_musig2.py](../../../../challenges/c894_musig1_ksum_vs_musig2.py) |
| `C895` | Lagrange Interpolation Duplicate x-Coordinate DoS | attack | [c895_lagrange_duplicate_x_dos.py](../../../../challenges/c895_lagrange_duplicate_x_dos.py) |
| `C896` | Feldman DKG Missing VSS Complaint Verification Bias | attack | [c896_dkg_missing_complaint_bias.py](../../../../challenges/c896_dkg_missing_complaint_bias.py) |
| `C897` | Threshold Partial-Signature Sabotage (Missing Share Verify) | attack | [c897_threshold_partial_sig_sabotage.py](../../../../challenges/c897_threshold_partial_sig_sabotage.py) |
| `C898` | Wesolowski VDF Non-Prime Challenge l Forgery | attack | [c898_wesolowski_vdf_prover_prime.py](../../../../challenges/c898_wesolowski_vdf_prover_prime.py) |
| `C899` | Shamir Degenerate Zero-Slope (a_1 == 0) Polynomial | attack | [c899_shamir_degenerate_zero_slope.py](../../../../challenges/c899_shamir_degenerate_zero_slope.py) |
| `C900` | ElGamal Small-Subgroup Confinement Attack | attack | [c900_elgamal_small_subgroup_confinement.py](../../../../challenges/c900_elgamal_small_subgroup_confinement.py) |
| `C901` | Shamir Unverified Share Cheating (Tompa-Woll) | attack | [c901_shamir_unverified_share_cheating.py](../../../../challenges/c901_shamir_unverified_share_cheating.py) |
| `C902` | Pietrzak VDF Fiat-Shamir mu-Binding Soundness Bug | attack | [c902_verifiable_delay_function_pietrzak_soundness_bug.py](../../../../challenges/c902_verifiable_delay_function_pietrzak_soundness_bug.py) |
| `C903` | Chou-Orlandi OT Missing Receiver-Point Subgroup Check | attack | [c903_ot_chou_orlandi_missing_sender_check.py](../../../../challenges/c903_ot_chou_orlandi_missing_sender_check.py) |
| `C904` | SSE Deterministic Trapdoor Frequency-Inference Attack | attack | [c904_sse_deterministic_trapdoor_frequency_inference.py](../../../../challenges/c904_sse_deterministic_trapdoor_frequency_inference.py) |
| `C905` | Threshold Paillier Missing Zero-Share / DLEQ Check | attack | [c905_paillier_threshold_missing_zero_share_check.py](../../../../challenges/c905_paillier_threshold_missing_zero_share_check.py) |
| `C906` | Shamir Zero x-Coordinate (x_i == 0) Secret Leak | attack | [c906_shamir_zero_x_coordinate_secret_leak.py](../../../../challenges/c906_shamir_zero_x_coordinate_secret_leak.py) |
| `C907` | Lagrange Interpolation Duplicate Index Zero-Division DoS | attack | [c907_lagrange_duplicate_index_zero_div.py](../../../../challenges/c907_lagrange_duplicate_index_zero_div.py) |
| `C908` | ElGamal Malleable Ciphertext Homomorphism | attack | [c908_elgamal_malleable_ciphertext_homomorphism.py](../../../../challenges/c908_elgamal_malleable_ciphertext_homomorphism.py) |
| `C909` | Shamir Blind Homomorphic Secret Mutation | attack | [c909_shamir_blind_homomorphic_secret_mutation.py](../../../../challenges/c909_shamir_blind_homomorphic_secret_mutation.py) |
| `C910` | MPC SPDZ Missing MAC Check Active Cheat | attack | [c910_mpc_spdz_missing_mac_check_active_cheat.py](../../../../challenges/c910_mpc_spdz_missing_mac_check_active_cheat.py) |
| `C911` | Path ORAM Stash-Overflow / Eviction-Failure Guard | attack | [c911_oblivious_ram_path_oram_stash_overflow.py](../../../../challenges/c911_oblivious_ram_path_oram_stash_overflow.py) |
| `C912` | Verifiable Encryption Missing DLEQ Ciphertext-to-Commitment Binding | attack | [c912_verifiable_encryption_missing_dleq_binding.py](../../../../challenges/c912_verifiable_encryption_missing_dleq_binding.py) |
| `C913` | Group Signature Revocation-List (RL) Bypass | attack | [c913_group_signature_revocation_list_bypass.py](../../../../challenges/c913_group_signature_revocation_list_bypass.py) |
| `C914` | Attribute-Based Encryption (ABE) Collusion Attack | attack | [c914_attribute_based_encryption_collusion_test.py](../../../../challenges/c914_attribute_based_encryption_collusion_test.py) |
| `C915` | Bidirectional Proxy Re-Encryption (PRE) Reverse-Key Abuse | attack | [c915_proxy_reencryption_bidirectional_abuse.py](../../../../challenges/c915_proxy_reencryption_bidirectional_abuse.py) |
| `C916` | RSW Time-Lock Puzzle Missing phi(N) Wipe Shortcut | attack | [c916_timelock_puzzle_rsw_missing_phi_wipe.py](../../../../challenges/c916_timelock_puzzle_rsw_missing_phi_wipe.py) |
| `C917` | Commit-Reveal Front-Running Missing Salt | attack | [c917_commit_reveal_front_running_missing_salt.py](../../../../challenges/c917_commit_reveal_front_running_missing_salt.py) |
| `C918` | Sealed-Bid Auction Missing Deposit Abort Attack | attack | [c918_sealed_bid_auction_missing_deposit_abort.py](../../../../challenges/c918_sealed_bid_auction_missing_deposit_abort.py) |
| `C919` | Randomness Beacon Last-Revealer Biasing Attack | attack | [c919_randomness_beacon_last_revealer_bias.py](../../../../challenges/c919_randomness_beacon_last_revealer_bias.py) |
| `C920` | MPC FROST / MuSig2 Rogue-Key Aggregation Attack | attack | [c920_mpc_frost_musig2_rogue_key_aggregation.py](../../../../challenges/c920_mpc_frost_musig2_rogue_key_aggregation.py) |
| `C921` | MPC OT Chou-Orlandi Missing Subgroup Check | attack | [c921_mpc_ot_chou_orlandi_malleability_check.py](../../../../challenges/c921_mpc_ot_chou_orlandi_malleability_check.py) |
| `C922` | TUF Root-Rotation Threshold Guard | attack | [c922_tuf_root_rotation_threshold_guard.py](../../../../challenges/c922_tuf_root_rotation_threshold_guard.py) |
| `C923` | DKG Rogue-Key Biasing Attack | attack | [c923_dkg_rogue_key_biasing_attack.py](../../../../challenges/c923_dkg_rogue_key_biasing_attack.py) |
| `C924` | Feldman VSS Share-Substitution Attack | attack | [c924_feldman_vss_share_substitution_attack.py](../../../../challenges/c924_feldman_vss_share_substitution_attack.py) |
| `C932` | FROST Threshold Nonce-Reuse Share Recovery | attack | [c932_frost_nonce_reuse_threshold.py](../../../../challenges/c932_frost_nonce_reuse_threshold.py) |
| `C933` | FROST DKG Missing Proof-of-Knowledge Rogue-Key Attack | attack | [c933_frost_dkg_missing_complaint.py](../../../../challenges/c933_frost_dkg_missing_complaint.py) |
| `C934` | MuSig2 Rogue-Key Aggregation Attack | attack | [c934_musig2_rogue_key_aggregation.py](../../../../challenges/c934_musig2_rogue_key_aggregation.py) |
| `C936` | SPDZ MAC-Check Omission Active Cheat | attack | [c936_spdz_mac_check_omission.py](../../../../challenges/c936_spdz_mac_check_omission.py) |
| `C937` | Chou-Orlandi OT Missing Receiver-Point Subgroup Check | attack | [c937_ot_chou_orlandi_sender_check.py](../../../../challenges/c937_ot_chou_orlandi_sender_check.py) |
| `C938` | PSI Malicious Receiver Duplicate/Size Probe | attack | [c938_psi_malicious_size_probe.py](../../../../challenges/c938_psi_malicious_size_probe.py) |
| `C941` | Feldman VSS Commitment-Gap Share Substitution | attack | [c941_feldman_vss_commitment_gap.py](../../../../challenges/c941_feldman_vss_commitment_gap.py) |
| `C942` | DKG Adaptive Rogue-Key Selection Biasing Attack | attack | [c942_dkg_rogue_key_biasing.py](../../../../challenges/c942_dkg_rogue_key_biasing.py) |
| `C944` | Paillier Reused Blinding Factor `r` Full Plaintext Recovery | attack | [c944_paillier_reused_r_plaintext_leak.py](../../../../challenges/c944_paillier_reused_r_plaintext_leak.py) |
| `C945` | Verifiable Encryption DLEQ Ciphertext-Binding Omission | attack | [c945_verifiable_encryption_dleq_omission.py](../../../../challenges/c945_verifiable_encryption_dleq_omission.py) |
| `C946` | Wesolowski VDF Small-Order Element Shortcut Attack | attack | [c946_vdf_wesolowski_small_order.py](../../../../challenges/c946_vdf_wesolowski_small_order.py) |

## hard (8)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C925` | Shamir Secret Sharing Additive Malleability Attack | attack | [c925_shamir_additive_malleability.py](../../../../challenges/c925_shamir_additive_malleability.py) |
| `C926` | Paillier Reused Blinding Factor `r` Difference Leak | attack | [c926_paillier_reused_r_leak.py](../../../../challenges/c926_paillier_reused_r_leak.py) |
| `C927` | ElGamal Ciphertext Malleability Attack | attack | [c927_elgamal_ciphertext_malleability.py](../../../../challenges/c927_elgamal_ciphertext_malleability.py) |
| `C928` | FROST ROS Concurrent-Session Forgery | attack | [c928_frost_ros_concurrent_forgery.py](../../../../challenges/c928_frost_ros_concurrent_forgery.py) |
| `C929` | MPC Beaver Triple Reuse Secret-Input Leak | attack | [c929_mpc_beaver_triple_reuse.py](../../../../challenges/c929_mpc_beaver_triple_reuse.py) |
| `C931` | GG20 MtA Identifiable-Abort Omission | attack | [c931_gg20_mta_abort_bias.py](../../../../challenges/c931_gg20_mta_abort_bias.py) |
| `C935` | MPC Beaver Triple Reuse Plaintext-Difference Leak | attack | [c935_beaver_triple_reuse_leak.py](../../../../challenges/c935_beaver_triple_reuse_leak.py) |
| `C939` | Garbled Circuit Free-XOR Delta LSB == 0 Leak | attack | [c939_garbled_circuit_free_xor_delta.py](../../../../challenges/c939_garbled_circuit_free_xor_delta.py) |

## advanced (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C930` | GG18 Threshold ECDSA Paillier Range-Proof Omission Attack | attack | [c930_gg18_paillier_range_proof_omission.py](../../../../challenges/c930_gg18_paillier_range_proof_omission.py) |
| `C943` | Threshold ECDSA Presignature Reuse Key Recovery | attack | [c943_threshold_ecdsa_presignature_reuse.py](../../../../challenges/c943_threshold_ecdsa_presignature_reuse.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
