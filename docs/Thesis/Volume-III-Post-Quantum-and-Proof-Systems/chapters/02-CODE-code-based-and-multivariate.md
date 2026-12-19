# Chapter 2 · `CODE` — Code-based and multivariate primitives

**Volume III** · chapter 2 of 4 · block `CODE` · `C760`–`C771` · 12 items

Domain as the registry defines it: Code-based and multivariate primitives.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/PQC_AND_QUANTUM.md](../../../../docs/PQC_AND_QUANTUM.md)

Tiers present: easy 2 · medium 3 · hard 5 · advanced 1 · extra 1

Tiers absent: none

Kind: attack 12 · model 0

## easy (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C760` | Code-Based Cross-Syndrome Salt-Omission Equality Leak | attack | [c760_cross_syndrome_salt_guard.py](../../../../challenges/c760_cross_syndrome_salt_guard.py) |
| `C761` | Classic McEliece Syndrome Weight & Canonical Ciphertext Guard | attack | [c761_classic_mceliece_syndrome_guard.py](../../../../challenges/c761_classic_mceliece_syndrome_guard.py) |

## medium (3)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C762` | Classic McEliece Goppa Support Leak via Reaction Oracle | attack | [c762_classic_mceliece_goppa_support_leak.py](../../../../challenges/c762_classic_mceliece_goppa_support_leak.py) |
| `C768` | GEPP / Multivariate Overdefined Linearisation Attack | attack | [c768_gepp_linearisation_attack.py](../../../../challenges/c768_gepp_linearisation_attack.py) |
| `C771` | Multivariate MinRank Key-Recovery Attack | attack | [c771_multivariate_rank_attack.py](../../../../challenges/c771_multivariate_rank_attack.py) |

## hard (5)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C764` | McEliece Goppa Support Leak via Reaction Oracle | attack | [c764_mceliece_goppa_support_leak.py](../../../../challenges/c764_mceliece_goppa_support_leak.py) |
| `C766` | MinRank Multivariate Key-Recovery Attack | attack | [c766_minrank_multivariate_recovery.py](../../../../challenges/c766_minrank_multivariate_recovery.py) |
| `C767` | HFE / HFEv- Grobner-Basis Low-Degree D Attack | attack | [c767_hfe_hfev_groebner_solve.py](../../../../challenges/c767_hfe_hfev_groebner_solve.py) |
| `C769` | QC-MDPC Syndrome-Decoding Low-Weight Error Recovery | attack | [c769_qc_mdpc_syndrome_decoding.py](../../../../challenges/c769_qc_mdpc_syndrome_decoding.py) |
| `C770` | ISD Prange Complexity-Curve Attack | attack | [c770_isd_prange_complexity_curve.py](../../../../challenges/c770_isd_prange_complexity_curve.py) |

## advanced (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C765` | Rainbow Reduced Oil-Subspace (Beullens) Attack | attack | [c765_rainbow_oil_subspace_reduced.py](../../../../challenges/c765_rainbow_oil_subspace_reduced.py) |

## extra (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C763` | Classic McEliece Prange Information-Set Decoding (ISD) | attack | [c763_mceliece_prange_isd.py](../../../../challenges/c763_mceliece_prange_isd.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
