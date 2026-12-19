# Chapter 3 · `HBS` — Hash-based and stateful signatures

**Volume III** · chapter 3 of 4 · block `HBS` · `C772`–`C787` · 16 items

Domain as the registry defines it: Hash-based and stateful signatures.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/PQC_AND_QUANTUM.md](../../../../docs/PQC_AND_QUANTUM.md)

Tiers present: easy 5 · medium 8 · hard 3

Tiers absent: advanced, extra

Kind: attack 16 · model 0

## easy (5)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C772` | LMS / HSS Leaf-Index Exhaustion Guard | attack | [c772_lms_hss_index_exhaustion_guard.py](../../../../challenges/c772_lms_hss_index_exhaustion_guard.py) |
| `C773` | XMSS^MT Hypertree Stateful Leaf-Index Guard | attack | [c773_xmss_mt_hypertree_state_guard.py](../../../../challenges/c773_xmss_mt_hypertree_state_guard.py) |
| `C782` | WOTS+ Checksum Omission Forward-Hash Forgery | attack | [c782_wots_checksum_omission_forgery.py](../../../../challenges/c782_wots_checksum_omission_forgery.py) |
| `C783` | Lamport OTS Key-Reuse Recovery | attack | [c783_lamport_ots_key_reuse_recovery.py](../../../../challenges/c783_lamport_ots_key_reuse_recovery.py) |
| `C784` | Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459) | attack | [c784_merkle_tree_odd_leaf_duplication.py](../../../../challenges/c784_merkle_tree_odd_leaf_duplication.py) |

## medium (8)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C774` | Lamport One-Time Signature (OTS) Keypair Reuse | attack | [c774_lamport_ots_reuse.py](../../../../challenges/c774_lamport_ots_reuse.py) |
| `C775` | WOTS+ Checksum Omission Forward-Hash Forgery | attack | [c775_wots_checksum_forgery.py](../../../../challenges/c775_wots_checksum_forgery.py) |
| `C776` | Merkle OTS Missing ADRS Domain-Separation Attack | attack | [c776_merkle_ots_missing_adrs.py](../../../../challenges/c776_merkle_ots_missing_adrs.py) |
| `C777` | XMSS Stateful OTS Index Rollback (VM Snapshot) Attack | attack | [c777_xmss_stateful_ots_index_rollback_vm.py](../../../../challenges/c777_xmss_stateful_ots_index_rollback_vm.py) |
| `C778` | LMS / XMSS State Reuse Attack | attack | [c778_lms_xmss_state_reuse_attack.py](../../../../challenges/c778_lms_xmss_state_reuse_attack.py) |
| `C785` | Merkle Unpinned-Root Inclusion Forgery | attack | [c785_merkle_unpinned_root_forgery.py](../../../../challenges/c785_merkle_unpinned_root_forgery.py) |
| `C786` | SPHINCS+ Hypertree PK.root Binding Guard | attack | [c786_sphincs_ht_root_binding.py](../../../../challenges/c786_sphincs_ht_root_binding.py) |
| `C787` | XMSS State Rollback (VM Snapshot) Attack | attack | [c787_xmss_state_rollback_vm.py](../../../../challenges/c787_xmss_state_rollback_vm.py) |

## hard (3)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C779` | XMSS Stateful Index Reuse Attack | attack | [c779_xmss_stateful_index_reuse.py](../../../../challenges/c779_xmss_stateful_index_reuse.py) |
| `C780` | Lamport OTS Complement Extraction Attack | attack | [c780_lamport_ots_complement_extraction.py](../../../../challenges/c780_lamport_ots_complement_extraction.py) |
| `C781` | XMSS Stateful Index Reuse Attack | attack | [c781_xmss_stateful_index_reuse.py](../../../../challenges/c781_xmss_stateful_index_reuse.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
