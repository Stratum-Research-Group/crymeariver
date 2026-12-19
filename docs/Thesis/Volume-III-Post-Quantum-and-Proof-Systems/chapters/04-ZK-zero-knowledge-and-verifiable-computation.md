# Chapter 4 · `ZK` — Zero-knowledge proofs and verifiable computation

**Volume III** · chapter 4 of 4 · block `ZK` · `C788`–`C879` · 92 items

Domain as the registry defines it: Zero-knowledge proofs and verifiable computation.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/ZK_AND_VERIFIABLE_COMPUTATION.md](../../../../docs/ZK_AND_VERIFIABLE_COMPUTATION.md)

Tiers present: easy 40 · medium 36 · hard 12 · advanced 4

Tiers absent: extra

Kind: attack 92 · model 0

## easy (40)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C788` | ZK-SNARK Underconstrained IsZero R1CS Gadget | attack | [c788_zk_snark_underconstrained_iszero_gadget.py](../../../../challenges/c788_zk_snark_underconstrained_iszero_gadget.py) |
| `C789` | ZK-STARK FRI Low-Degree Grinding with Weak PoW | attack | [c789_zk_stark_fri_low_degree_grinding_weak_pow.py](../../../../challenges/c789_zk_stark_fri_low_degree_grinding_weak_pow.py) |
| `C790` | Groth16 Proof Malleability (r*A, r^{-1}*B, C) Rescaling | attack | [c790_groth16_malleability_r_s_rescaling.py](../../../../challenges/c790_groth16_malleability_r_s_rescaling.py) |
| `C791` | ZK Lasso / Jolt Table Decomposition Range-Check Omission | attack | [c791_zk_lasso_jolt_table_decomposition_check.py](../../../../challenges/c791_zk_lasso_jolt_table_decomposition_check.py) |
| `C792` | ZK PLONK Permutation Grand-Product Z(1) == 1 Boundary Omission | attack | [c792_zk_plonk_permutation_grand_product_check.py](../../../../challenges/c792_zk_plonk_permutation_grand_product_check.py) |
| `C793` | Plookup / PLONK Lookup Grand-Product Z(1) == 1 Boundary Omission | attack | [c793_plonk_lookup_boundary.py](../../../../challenges/c793_plonk_lookup_boundary.py) |
| `C794` | ZK Fiat-Shamir Transcript Omission (Frozen Heart) | attack | [c794_zk_fiat_shamir_transcript_omission.py](../../../../challenges/c794_zk_fiat_shamir_transcript_omission.py) |
| `C795` | Nova IVC Folding Soundness (Cross-Term T Binding) | attack | [c795_nova_ivc_folding_soundness.py](../../../../challenges/c795_nova_ivc_folding_soundness.py) |
| `C796` | PLONK Permutation Z(1) == 1 Boundary Omission | attack | [c796_plonk_permutation_boundary.py](../../../../challenges/c796_plonk_permutation_boundary.py) |
| `C797` | STARK FRI Weak PoW Grinding Attack | attack | [c797_stark_fri_grinding.py](../../../../challenges/c797_stark_fri_grinding.py) |
| `C798` | Circom Division-by-Zero Underconstrained R1CS Gadget | attack | [c798_circom_div_zero_constraint.py](../../../../challenges/c798_circom_div_zero_constraint.py) |
| `C799` | zkVM Unaligned Memory-Access Constraint Omission | attack | [c799_zkvm_memory_alignment.py](../../../../challenges/c799_zkvm_memory_alignment.py) |
| `C800` | Groth16 Proof Malleability (r*A, r^{-1}*B, C) Rescaling | attack | [c800_groth16_malleability.py](../../../../challenges/c800_groth16_malleability.py) |
| `C801` | ZK Range-Check Alias Wrap-Around (bits >= p) | attack | [c801_zk_range_alias_wraparound.py](../../../../challenges/c801_zk_range_alias_wraparound.py) |
| `C802` | LogUp Lookup-Argument Pole Soundness Guard | attack | [c802_logup_pole_soundness_guard.py](../../../../challenges/c802_logup_pole_soundness_guard.py) |
| `C803` | Binius Binary-Tower Subfield Embedding Guard | attack | [c803_binius_binary_tower_guard.py](../../../../challenges/c803_binius_binary_tower_guard.py) |
| `C804` | HyperNova CCS Folding Sumcheck Degree Guard | attack | [c804_hypernova_folding_degree_guard.py](../../../../challenges/c804_hypernova_folding_degree_guard.py) |
| `C805` | RISC-V zkVM ECALL Host-Witness Constraint Guard | attack | [c805_riscv_zkvm_ecall_witness_guard.py](../../../../challenges/c805_riscv_zkvm_ecall_witness_guard.py) |
| `C806` | Jolt / Lasso Subtable Chunk Range-Check Guard | attack | [c806_jolt_lasso_subtable_guard.py](../../../../challenges/c806_jolt_lasso_subtable_guard.py) |
| `C807` | Spartan Sumcheck Round-Polynomial Degree Guard | attack | [c807_spartan_sumcheck_degree_guard.py](../../../../challenges/c807_spartan_sumcheck_degree_guard.py) |
| `C808` | UltraHonk Permutation Grand-Product Z(1) == 1 Guard | attack | [c808_ultrahonk_permutation_guard.py](../../../../challenges/c808_ultrahonk_permutation_guard.py) |
| `C809` | ProtoGalaxy Folding Vanishing-Polynomial Transcript Guard | attack | [c809_protogalaxy_vanishing_poly_guard.py](../../../../challenges/c809_protogalaxy_vanishing_poly_guard.py) |
| `C810` | Plonky3 Batch-FRI Domain-Size Alignment Guard | attack | [c810_plonky3_batch_fri_domain_guard.py](../../../../challenges/c810_plonky3_batch_fri_domain_guard.py) |
| `C811` | SHPLONK Multipoint Opening Z_T(z) != 0 Guard | attack | [c811_shplonk_multipoint_opening_guard.py](../../../../challenges/c811_shplonk_multipoint_opening_guard.py) |
| `C812` | Halo2 Custom-Gate Degree-Bound Guard | attack | [c812_halo2_custom_gate_degree_guard.py](../../../../challenges/c812_halo2_custom_gate_degree_guard.py) |
| `C813` | zkVM Groth16 Wrapper Public-Input Range-Check Guard | attack | [c813_zkvm_groth16_wrapper_input_guard.py](../../../../challenges/c813_zkvm_groth16_wrapper_input_guard.py) |
| `C814` | FRI PCS Merkle-Cap Length Guard | attack | [c814_fri_pcs_merkle_cap_guard.py](../../../../challenges/c814_fri_pcs_merkle_cap_guard.py) |
| `C815` | PLONK Public-Inputs Ordering & Length Guard | attack | [c815_plonk_public_inputs_order_guard.py](../../../../challenges/c815_plonk_public_inputs_order_guard.py) |
| `C816` | zkVM Memory-Consistency Timestamp Ordering Forgery | attack | [c816_zkvm_memory_timestamp_forge.py](../../../../challenges/c816_zkvm_memory_timestamp_forge.py) |
| `C817` | R1CS Booleanity b * (b - 1) == 0 Omission | attack | [c817_r1cs_booleanity_omission.py](../../../../challenges/c817_r1cs_booleanity_omission.py) |
| `C818` | Circom Unassigned / Unconstrained Output Signal (<-- vs <==) | attack | [c818_circom_unassigned_output_signal.py](../../../../challenges/c818_circom_unassigned_output_signal.py) |
| `C819` | Halo2 Advice-Cell Selector-Gate Omission | attack | [c819_halo2_advice_unconstrained_cell.py](../../../../challenges/c819_halo2_advice_unconstrained_cell.py) |
| `C820` | STARK DEEP-ALI Out-of-Domain Point `z in H` Forgery | attack | [c820_stark_deep_ali_z_in_domain.py](../../../../challenges/c820_stark_deep_ali_z_in_domain.py) |
| `C821` | Recursive SNARK Pasta (Pallas/Vesta) Field-Wrap Guard | attack | [c821_recursive_snark_pasta_field_wrap.py](../../../../challenges/c821_recursive_snark_pasta_field_wrap.py) |
| `C822` | PLONK Custom-Gate Selector Overlap Guard | attack | [c822_plonk_custom_gate_selector_overlap.py](../../../../challenges/c822_plonk_custom_gate_selector_overlap.py) |
| `C823` | FRI Low-Degree Query-Count Floor Guard | attack | [c823_fri_low_degree_query_floor.py](../../../../challenges/c823_fri_low_degree_query_floor.py) |
| `C824` | Plookup Duplicate Table-Entry / Z(1) == 1 Boundary Guard | attack | [c824_plookup_duplicate_table_entry.py](../../../../challenges/c824_plookup_duplicate_table_entry.py) |
| `C857` | Groth16 Missing Public-Input Length/IC Check Forgery | attack | [c857_groth16_missing_public_input_forgery.py](../../../../challenges/c857_groth16_missing_public_input_forgery.py) |
| `C867` | Bulletproofs Unconstrained Bit Decomposition | attack | [c867_bulletproofs_unconstrained_bit_decomposition.py](../../../../challenges/c867_bulletproofs_unconstrained_bit_decomposition.py) |
| `C876` | Fiat-Shamir Weak Hash / PoW Grinding Attack | attack | [c876_fiat_shamir_weak_hash_grinding.py](../../../../challenges/c876_fiat_shamir_weak_hash_grinding.py) |

## medium (36)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C825` | ZK-SNARK Underconstrained Field Wrap-Around (bits >= P) | attack | [c825_zksnark_underconstrained_wrap.py](../../../../challenges/c825_zksnark_underconstrained_wrap.py) |
| `C826` | GG18 Threshold ECDSA MtA Missing Range-Proof Extraction | attack | [c826_gg18_mta_range_proof_extraction.py](../../../../challenges/c826_gg18_mta_range_proof_extraction.py) |
| `C827` | Poseidon / MiMC Low-Round Algebraic Interpolation Attack | attack | [c827_poseidon_mimc_interpolation.py](../../../../challenges/c827_poseidon_mimc_interpolation.py) |
| `C828` | Bulletproofs Zero Fiat-Shamir Challenge Forgery | attack | [c828_bulletproofs_zero_challenge.py](../../../../challenges/c828_bulletproofs_zero_challenge.py) |
| `C829` | STARK FRI Query-Count Soundness Floor | attack | [c829_stark_fri_query_soundness.py](../../../../challenges/c829_stark_fri_query_soundness.py) |
| `C830` | ZK Shielded-Pool Unvalidated Merkle Root Forgery | attack | [c830_zk_pool_unvalidated_root.py](../../../../challenges/c830_zk_pool_unvalidated_root.py) |
| `C831` | ZK Range-Proof Missing Lower-Bound Wrap-Around | attack | [c831_range_proof_missing_lower_bound.py](../../../../challenges/c831_range_proof_missing_lower_bound.py) |
| `C832` | Groth16 Public-Input Field Aliasing (x >= P) | attack | [c832_groth16_public_input_aliasing.py](../../../../challenges/c832_groth16_public_input_aliasing.py) |
| `C833` | ZK Public Nullifier Linkability Attack | attack | [c833_zk_public_nullifier_linkability.py](../../../../challenges/c833_zk_public_nullifier_linkability.py) |
| `C834` | PLONK Fiat-Shamir Missing Public Inputs | attack | [c834_plonk_fiat_shamir_missing_public_inputs.py](../../../../challenges/c834_plonk_fiat_shamir_missing_public_inputs.py) |
| `C835` | Bulletproofs Unconstrained Bit Decomposition | attack | [c835_bulletproofs_unconstrained_bit_decomposition.py](../../../../challenges/c835_bulletproofs_unconstrained_bit_decomposition.py) |
| `C836` | Ring Signature Missing Key-Image Double-Spend Attack | attack | [c836_ring_signature_missing_key_image_double_spend.py](../../../../challenges/c836_ring_signature_missing_key_image_double_spend.py) |
| `C837` | Monero Bulletproof+ Transcript Domain-Separation Omission | attack | [c837_monero_bulletproof_plus_transcript_sep.py](../../../../challenges/c837_monero_bulletproof_plus_transcript_sep.py) |
| `C838` | Halo2 IPA Missing Blinding Factor Zero-Knowledge Leak | attack | [c838_halo2_ipa_missing_blind_zero_knowledge.py](../../../../challenges/c838_halo2_ipa_missing_blind_zero_knowledge.py) |
| `C839` | Nova Folding Missing Cross-Term T Commitment | attack | [c839_nova_folding_missing_cross_term_commit.py](../../../../challenges/c839_nova_folding_missing_cross_term_commit.py) |
| `C840` | PLONK Permutation Copy-Constraint Z(1) == 1 Omission | attack | [c840_plonk_permutation_copy_constraint_missing.py](../../../../challenges/c840_plonk_permutation_copy_constraint_missing.py) |
| `C841` | ZK R1CS Underconstrained Num2Bits Field Alias | attack | [c841_zk_r1cs_underconstrained_num2bits_alias.py](../../../../challenges/c841_zk_r1cs_underconstrained_num2bits_alias.py) |
| `C842` | ZK STARK AIR Missing Boundary Constraint | attack | [c842_zk_stark_air_missing_boundary_constraint.py](../../../../challenges/c842_zk_stark_air_missing_boundary_constraint.py) |
| `C843` | ZK LogUp Multiplicity Overflow Soundness | attack | [c843_zk_logup_multiplicity_overflow_soundness.py](../../../../challenges/c843_zk_logup_multiplicity_overflow_soundness.py) |
| `C844` | HyperNova Folding Missing Slack/Cross-Term Commitment | attack | [c844_zk_hypernova_folding_missing_slack_error_term.py](../../../../challenges/c844_zk_hypernova_folding_missing_slack_error_term.py) |
| `C845` | PLONK Copy-Constraint Wiring Z(1) == 1 Guard | attack | [c845_plonk_copy_constraint_wiring_guard.py](../../../../challenges/c845_plonk_copy_constraint_wiring_guard.py) |
| `C846` | Groth16 IC Length-Match Guard | attack | [c846_groth16_ic_length_match_guard.py](../../../../challenges/c846_groth16_ic_length_match_guard.py) |
| `C847` | Halo2 Lookup-Table Range-Check Guard | attack | [c847_halo2_lookup_table_range_guard.py](../../../../challenges/c847_halo2_lookup_table_range_guard.py) |
| `C848` | Nova IVC Step-Counter Monotonicity Guard | attack | [c848_nova_ivc_step_counter_guard.py](../../../../challenges/c848_nova_ivc_step_counter_guard.py) |
| `C849` | STARK AIR Transition Polynomial Degree-Bound Bypass | attack | [c849_stark_air_transition_degree_guard.py](../../../../challenges/c849_stark_air_transition_degree_guard.py) |
| `C850` | HyperNova Cross-Term T Omission Attack | attack | [c850_hypernova_crossterm_omission_attack.py](../../../../challenges/c850_hypernova_crossterm_omission_attack.py) |
| `C851` | Groth16 Alpha-Beta Rerandomization Malleability | attack | [c851_groth16_alpha_beta_rerandomize_attack.py](../../../../challenges/c851_groth16_alpha_beta_rerandomize_attack.py) |
| `C858` | Groth16 Rerandomisation Malleability (r*A, r^{-1}*B, C) | attack | [c858_groth16_rerandomisation_malleability.py](../../../../challenges/c858_groth16_rerandomisation_malleability.py) |
| `C862` | STARK AIR Missing Boundary Constraint Forgery | attack | [c862_stark_air_missing_boundary_forgery.py](../../../../challenges/c862_stark_air_missing_boundary_forgery.py) |
| `C866` | Plookup Table Commitment Omission in Fiat-Shamir | attack | [c866_plookup_table_commitment_omission.py](../../../../challenges/c866_plookup_table_commitment_omission.py) |
| `C868` | Bulletproofs Transcript Domain-Separation Omission | attack | [c868_bulletproofs_transcript_separation.py](../../../../challenges/c868_bulletproofs_transcript_separation.py) |
| `C873` | KZG Opening Degree-Bound Omission | attack | [c873_kzg_opening_degree_bound.py](../../../../challenges/c873_kzg_opening_degree_bound.py) |
| `C874` | Sumcheck Round-Polynomial Degree Mismatch | attack | [c874_sumcheck_degree_round_mismatch.py](../../../../challenges/c874_sumcheck_degree_round_mismatch.py) |
| `C875` | Sigma-Protocol Commitment-R Reuse Witness Extraction | attack | [c875_sigma_protocol_challenge_reuse.py](../../../../challenges/c875_sigma_protocol_challenge_reuse.py) |
| `C877` | ZK Nullifier Linkability Attack | attack | [c877_zk_nullifier_linkability.py](../../../../challenges/c877_zk_nullifier_linkability.py) |
| `C878` | ZK Public-Input Field Aliasing (x >= P) | attack | [c878_zk_public_input_aliasing.py](../../../../challenges/c878_zk_public_input_aliasing.py) |

## hard (12)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C852` | PLONK Fiat-Shamir Last-Challenge Omission (Frozen Heart) | attack | [c852_plonk_fiat_shamir_last_challenge.py](../../../../challenges/c852_plonk_fiat_shamir_last_challenge.py) |
| `C853` | Groth16 Proof Malleability (r*A, r^{-1}*B, C) | attack | [c853_groth16_proof_malleability.py](../../../../challenges/c853_groth16_proof_malleability.py) |
| `C854` | Plookup Missing Table Commitment in Fiat-Shamir | attack | [c854_lookup_plookup_missing_table_commitment.py](../../../../challenges/c854_lookup_plookup_missing_table_commitment.py) |
| `C855` | ZK FRI Low-Degree Proximity-Gap Query-Count Forgery | attack | [c855_zk_fri_low_degree_proximity_gap_forgery.py](../../../../challenges/c855_zk_fri_low_degree_proximity_gap_forgery.py) |
| `C856` | GG20 Threshold ECDSA Paillier Range-Proof Omission | attack | [c856_gg20_paillier_range_proof.py](../../../../challenges/c856_gg20_paillier_range_proof.py) |
| `C861` | Halo2 Unconstrained Advice-Cell Selector Forgery | attack | [c861_halo2_unconstrained_advice_forgery.py](../../../../challenges/c861_halo2_unconstrained_advice_forgery.py) |
| `C863` | STARK FRI Weak PoW Grinding Soundness | attack | [c863_stark_fri_grinding_soundness.py](../../../../challenges/c863_stark_fri_grinding_soundness.py) |
| `C864` | FRI Low-Degree Proximity-Gap Query-Count Floor | attack | [c864_fri_low_degree_proximity_gap.py](../../../../challenges/c864_fri_low_degree_proximity_gap.py) |
| `C865` | LogUp Multiplicity Overflow Soundness | attack | [c865_logup_multiplicity_overflow.py](../../../../challenges/c865_logup_multiplicity_overflow.py) |
| `C869` | Circom Underconstrained Signal Double-Spend | attack | [c869_circom_underconstrained_signal_double_spend.py](../../../../challenges/c869_circom_underconstrained_signal_double_spend.py) |
| `C871` | HyperNova Slack-Term T Omission Attack | attack | [c871_hypernova_slack_term_omission.py](../../../../challenges/c871_hypernova_slack_term_omission.py) |
| `C879` | zkVM Constraint Completeness (Underconstrained IsZero) | attack | [c879_zkvm_constraint_completeness.py](../../../../challenges/c879_zkvm_constraint_completeness.py) |

## advanced (4)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C859` | PLONK Fiat-Shamir Last-Challenge Omission | attack | [c859_plonk_fiat_shamir_last_challenge.py](../../../../challenges/c859_plonk_fiat_shamir_last_challenge.py) |
| `C860` | PLONK Permutation Missing Copy-Constraint Z(1) == 1 | attack | [c860_plonk_permutation_missing_copy_constraint.py](../../../../challenges/c860_plonk_permutation_missing_copy_constraint.py) |
| `C870` | Nova Folding Cross-Term T Omission Attack | attack | [c870_nova_folding_cross_term_omission.py](../../../../challenges/c870_nova_folding_cross_term_omission.py) |
| `C872` | Recursive SNARK Field-Wrap Aliasing | attack | [c872_recursive_snark_field_wrap.py](../../../../challenges/c872_recursive_snark_field_wrap.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
