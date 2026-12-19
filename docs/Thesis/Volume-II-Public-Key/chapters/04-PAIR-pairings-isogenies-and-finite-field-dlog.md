# Chapter 4 · `PAIR` — Pairings, isogenies, finite-field DLP, other groups

**Volume II** · chapter 4 of 4 · block `PAIR` · `C624`–`C656` · 33 items

Domain as the registry defines it: Pairings, isogenies, finite-field DLP, other groups.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/ECC_DLOG_AND_PAIRINGS.md](../../../../docs/ECC_DLOG_AND_PAIRINGS.md)

Tiers present: easy 8 · medium 15 · hard 8 · advanced 1 · extra 1

Tiers absent: none

Kind: attack 27 · model 6

## easy (8)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C624` | Pairing-Based BLS12-381 Missing G2 Subgroup Check Forgery | attack | [c624_pairing_bls12_381_subgroup_check_missing.py](../../../../challenges/c624_pairing_bls12_381_subgroup_check_missing.py) |
| `C625` | SQIsign Quaternion Norm-Equation & Backtracking Guard | attack | [c625_sqisign_quaternion_norm_guard.py](../../../../challenges/c625_sqisign_quaternion_norm_guard.py) |
| `C626` | EIP-4844 KZG Blob Versioned-Hash Binding Guard | attack | [c626_eip4844_kzg_blob_versioned_hash_guard.py](../../../../challenges/c626_eip4844_kzg_blob_versioned_hash_guard.py) |
| `C627` | BLS12-381 Sync-Committee Aggregate Pubkey Subgroup & Infinity Guard | attack | [c627_bls12381_sync_committee_subgroup_guard.py](../../../../challenges/c627_bls12381_sync_committee_subgroup_guard.py) |
| `C628` | Verkle-Tree IPA Commitment-Update Binding Guard | attack | [c628_verkle_ipa_update_binding_guard.py](../../../../challenges/c628_verkle_ipa_update_binding_guard.py) |
| `C629` | EIP-4844 Blob KZG Versioned Hash Binding Attack | attack | [c629_eip4844_blob_kzg_versioned_hash.py](../../../../challenges/c629_eip4844_blob_kzg_versioned_hash.py) |
| `C652` | KZG Toxic-Waste Tau Recovery & Arbitrary Opening Forgery | attack | [c652_kzg_toxic_waste_tau_recovery.py](../../../../challenges/c652_kzg_toxic_waste_tau_recovery.py) |
| `C654` | Pairing Final Exponentiation Skip Attack | attack | [c654_pairing_final_exponentiation_skip.py](../../../../challenges/c654_pairing_final_exponentiation_skip.py) |

## medium (15)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C630` | KZG Polynomial Commitment Trusted-Setup Toxic-Waste (tau) Forgery | model | [c630_kzg_toxic_waste_forgery.py](../../../../challenges/c630_kzg_toxic_waste_forgery.py) |
| `C631` | BLS Aggregate / Multi-Signature Rogue-Key Attack | model | [c631_bls_rogue_key_pop_missing.py](../../../../challenges/c631_bls_rogue_key_pop_missing.py) |
| `C632` | KZG Polynomial Commitment Toxic-Waste Tau Trapdoor Forgery | model | [c632_kzg_missing_trusted_setup_tau_leak.py](../../../../challenges/c632_kzg_missing_trusted_setup_tau_leak.py) |
| `C633` | Verkle Tree / IPA Inner-Product Argument Missing Domain Separation | model | [c633_verkle_tree_ipa_missing_domain_sep.py](../../../../challenges/c633_verkle_tree_ipa_missing_domain_sep.py) |
| `C634` | SQIsign Isogeny Signature Backtracking-Step Leakage | attack | [c634_sqisign_isogeny_backtracking_leak.py](../../../../challenges/c634_sqisign_isogeny_backtracking_leak.py) |
| `C635` | Threshold BLS DKG Missing Complaint / Qualification Phase | model | [c635_threshold_bls_dkg_missing_complaint_phase.py](../../../../challenges/c635_threshold_bls_dkg_missing_complaint_phase.py) |
| `C636` | KZG Polynomial Commitment Trusted-Setup Toxic-Waste (`tau`) Forgery | model | [c636_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py](../../../../challenges/c636_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py) |
| `C637` | BLS12-381 Naive Rogue-Key Aggregation vs Hash-Coefficient Weighting | attack | [c637_bls12_381_naive_rogue_key_attack.py](../../../../challenges/c637_bls12_381_naive_rogue_key_attack.py) |
| `C638` | Brainpool a != -3 Jacobian Doubling Formula Mismatch Attack | attack | [c638_brainpool_a_minus3_jacobian_mismatch_attack.py](../../../../challenges/c638_brainpool_a_minus3_jacobian_mismatch_attack.py) |
| `C648` | Smart's p-Adic Anomalous Curve Attack (#E(F_p) == p) | attack | [c648_smart_anomalous_padic.py](../../../../challenges/c648_smart_anomalous_padic.py) |
| `C650` | Index Calculus in Small-Factor-Base Multiplicative Group | attack | [c650_index_calculus_gf2n_40.py](../../../../challenges/c650_index_calculus_gf2n_40.py) |
| `C651` | BLS12-381 Pairing Subgroup Confusion Attack | attack | [c651_bls12_pairing_subgroup_confusion.py](../../../../challenges/c651_bls12_pairing_subgroup_confusion.py) |
| `C653` | KZG Degree-Bound Forgery (Missing Shift Pairing Check) | attack | [c653_kzg_degree_bound_forgery.py](../../../../challenges/c653_kzg_degree_bound_forgery.py) |
| `C655` | Genus-2 Hyperelliptic Curve Jacobian Index Calculus | attack | [c655_genus2_hyperelliptic_index_calculus.py](../../../../challenges/c655_genus2_hyperelliptic_index_calculus.py) |
| `C656` | Imaginary Quadratic Class-Group Cl(Delta) DLog Recovery | attack | [c656_class_group_dlog_imaginary_quadratic.py](../../../../challenges/c656_class_group_dlog_imaginary_quadratic.py) |

## hard (8)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C639` | BLS Aggregate Signature Rogue-Key Forgery vs. Proof-of-Possession (PoP) | attack | [c639_bls_rogue_key_aggregate_forgery.py](../../../../challenges/c639_bls_rogue_key_aggregate_forgery.py) |
| `C640` | KZG Trusted-Setup Leaked Toxic-Waste (tau) Opening Forgery vs MPC Ceremony Control. | attack | [c640_kzg_trusted_setup_tau_leak.py](../../../../challenges/c640_kzg_trusted_setup_tau_leak.py) |
| `C641` | KZG polynomial commitment degree-bound forge attack over BLS12-381. | attack | [c641_kzg_degree_bound_forge_attack.py](../../../../challenges/c641_kzg_degree_bound_forge_attack.py) |
| `C642` | BLS12-381 domain separation tag (DST) collision attack. | attack | [c642_bls12_381_dst_collision_attack.py](../../../../challenges/c642_bls12_381_dst_collision_attack.py) |
| `C645` | CSIDH Class-Group Action Timing / Dummy-Free Key Recovery | attack | [c645_csidh_class_group_action_recovery.py](../../../../challenges/c645_csidh_class_group_action_recovery.py) |
| `C646` | MOV / Frey-Ruck Embedding-Degree-6 Pairing DLog Reduction | attack | [c646_mov_degree6_pairing_dlog.py](../../../../challenges/c646_mov_degree6_pairing_dlog.py) |
| `C647` | Frey-Ruck Trace-Zero / k=1 Tate Pairing ECDLP Reduction | attack | [c647_frey_ruck_trace_zero.py](../../../../challenges/c647_frey_ruck_trace_zero.py) |
| `C649` | GHS Weil Descent Attack on Genus-4 Extension Field E(F_{2^{4m}}) | attack | [c649_ghs_weil_descent_genus4.py](../../../../challenges/c649_ghs_weil_descent_genus4.py) |

## advanced (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C644` | SIDH Auxiliary Torsion-Point Validation Bypass (GPST Attack) | attack | [c644_sidh_aux_point_validation.py](../../../../challenges/c644_sidh_aux_point_validation.py) |

## extra (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C643` | SIDH / SIKE Castryck-Decru Full Key Recovery (NPAIR01) | attack | [c643_sidh_castryck_decru_full.py](../../../../challenges/c643_sidh_castryck_decru_full.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
