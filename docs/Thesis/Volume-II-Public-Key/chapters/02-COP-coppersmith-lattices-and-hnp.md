# Chapter 2 · `COP` — Coppersmith, lattices on RSA, knapsacks, and HNP

**Volume II** · chapter 2 of 4 · block `COP` · `C442`–`C482` · 41 items

Domain as the registry defines it: Coppersmith, lattices on RSA, knapsacks, and HNP.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/RSA_FACTORING_AND_LATTICES.md](../../../../docs/RSA_FACTORING_AND_LATTICES.md)

Tiers present: easy 3 · medium 12 · hard 13 · advanced 9 · extra 4

Tiers absent: none

Kind: attack 33 · model 8

## easy (3)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C442` | Boneh-Durfee small private exponent (d < N^0.292) attack. | model | [c442_boneh_durfee_lattice_bound.py](../../../../challenges/c442_boneh_durfee_lattice_bound.py) |
| `C443` | Franklin-Reiter related-message attack (e=3, m2 = m1 + 1). | model | [c443_franklin_reiter_linear_pad.py](../../../../challenges/c443_franklin_reiter_linear_pad.py) |
| `C482` | Lll Basis Quality Metric Benchmark (NCOP20) | attack | [c482_lll_basis_quality_metric_benchmark.py](../../../../challenges/c482_lll_basis_quality_metric_benchmark.py) |

## medium (12)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C444` | Post-Quantum Cryptography (FIPS 203 ML-KEM & FIPS 204 ML-DSA) ACVP Verification. | model | [c444_pqc_acvp.py](../../../../challenges/c444_pqc_acvp.py) |
| `C445` | Merkle-Hellman Superincreasing Knapsack Trapdoor Break | model | [c445_merkle_hellman_knapsack_lll_recovery.py](../../../../challenges/c445_merkle_hellman_knapsack_lll_recovery.py) |
| `C446` | RSA Partial Key Exposure (Known LSBs of `d` Recover `p, q`) | model | [c446_rsa_boneh_glenn_partial_key_exposure_lsb.py](../../../../challenges/c446_rsa_boneh_glenn_partial_key_exposure_lsb.py) |
| `C447` | Franklin-Reiter Related-Message RSA Recovery via Polynomial GCD | model | [c447_rsa_coppersmith_franklin_reiter_affine_gcd.py](../../../../challenges/c447_rsa_coppersmith_franklin_reiter_affine_gcd.py) |
| `C448` | C448 [MODEL]: ML-DSA (FIPS 204) ACVP KeyGen & Sign/Verify Conformance via dilithium_py. | model | [c448_dilithium_acvp_keygen_conformance.py](../../../../challenges/c448_dilithium_acvp_keygen_conformance.py) |
| `C465` | Coppersmith Gf2N Small Root (NCOP03) | attack | [c465_coppersmith_gf2n_small_root.py](../../../../challenges/c465_coppersmith_gf2n_small_root.py) |
| `C466` | Coppersmith Unknown Modulus Divisor (NCOP04) | attack | [c466_coppersmith_unknown_modulus_divisor.py](../../../../challenges/c466_coppersmith_unknown_modulus_divisor.py) |
| `C468` | LLL Delta-Parameter Sweep & Coppersmith Root Boundary | attack | [c468_lll_delta_sweep_root_boundary.py](../../../../challenges/c468_lll_delta_sweep_root_boundary.py) |
| `C469` | Simultaneous Diophantine Lagrange (NCOP07) | attack | [c469_simultaneous_diophantine_lagrange.py](../../../../challenges/c469_simultaneous_diophantine_lagrange.py) |
| `C472` | Hidden Subset Sum Nguyen Stern (NCOP10) | attack | [c472_hidden_subset_sum_nguyen_stern.py](../../../../challenges/c472_hidden_subset_sum_nguyen_stern.py) |
| `C479` | Noisy Knapsack Denser (NCOP17) | attack | [c479_noisy_knapsack_denser.py](../../../../challenges/c479_noisy_knapsack_denser.py) |
| `C480` | Coppersmith Composite Gcd Obstruction (NCOP18) | attack | [c480_coppersmith_composite_gcd_obstruction.py](../../../../challenges/c480_coppersmith_composite_gcd_obstruction.py) |

## hard (13)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C449` | Franklin-Reiter Related-Message RSA Attack (e=3, 2048-bit, 50 seeded trials). | attack | [c449_franklin_reiter.py](../../../../challenges/c449_franklin_reiter.py) |
| `C450` | Babai's Nearest Plane CVP & LLL Orthogonality Defect. | attack | [c450_babai_cvp.py](../../../../challenges/c450_babai_cvp.py) |
| `C451` | LWE-to-CVP Reduction via Babai's Nearest Plane & LLL/BKZ. | attack | [c451_lwe_babai_cvp.py](../../../../challenges/c451_lwe_babai_cvp.py) |
| `C452` | Hastad Broadcast Attack (e = 5, 1024-bit RSA). | attack | [c452_hastad_e5.py](../../../../challenges/c452_hastad_e5.py) |
| `C453` | Hastad Broadcast Attack with Known Scaling (m_i = a_i * m, e = 3). | attack | [c453_hastad_linear_scale.py](../../../../challenges/c453_hastad_linear_scale.py) |
| `C454` | Merkle-Hellman Knapsack Cryptosystem Break via fpylll LLL | attack | [c454_knapsack_lll_break.py](../../../../challenges/c454_knapsack_lll_break.py) |
| `C455` | RSA e=3 Known-Prefix Short-Suffix Recovery | attack | [c455_rsa_small_e_coppersmith_pad.py](../../../../challenges/c455_rsa_small_e_coppersmith_pad.py) |
| `C456` | ROCA (CVE-2017-15361) Infineon Primorial Prime Fingerprinting | attack | [c456_rsa_roca_coppersmith_primorial_fingerprint.py](../../../../challenges/c456_rsa_roca_coppersmith_primorial_fingerprint.py) |
| `C464` | Coppersmith Bivariate Resultant Vs Groebner (NCOP02) | attack | [c464_coppersmith_bivariate_resultant_vs_groebner.py](../../../../challenges/c464_coppersmith_bivariate_resultant_vs_groebner.py) |
| `C467` | Bkz Blocksize Sweep Coppersmith (NCOP05) | attack | [c467_bkz_blocksize_sweep_coppersmith.py](../../../../challenges/c467_bkz_blocksize_sweep_coppersmith.py) |
| `C475` | Truncated Lcg Frieze 3Outputs (NCOP13) | attack | [c475_truncated_lcg_frieze_3outputs.py](../../../../challenges/c475_truncated_lcg_frieze_3outputs.py) |
| `C476` | Bdd Enumeration Vs Babai (NCOP14) | attack | [c476_bdd_enumeration_vs_babai.py](../../../../challenges/c476_bdd_enumeration_vs_babai.py) |
| `C478` | Ntru Overstretched Dimension Sweep (NCOP16) | attack | [c478_ntru_overstretched_dimension_sweep.py](../../../../challenges/c478_ntru_overstretched_dimension_sweep.py) |

## advanced (9)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C457` | Hastad Broadcast Attack (e=3, k=3 recipients, 2048-bit moduli, 200 seeds) | attack | [c457_hastad_broadcast.py](../../../../challenges/c457_hastad_broadcast.py) |
| `C458` | """ | attack | [c458_coppersmith_stereotyped.sage](../../../../challenges/c458_coppersmith_stereotyped.sage) |
| `C463` | Howgrave Graham Approximate Divisor Sweep (NCOP01) | attack | [c463_howgrave_graham_approximate_divisor_sweep.py](../../../../challenges/c463_howgrave_graham_approximate_divisor_sweep.py) |
| `C470` | Hnp Boneh Venkatesan 8Bit (NCOP08) | attack | [c470_hnp_boneh_venkatesan_8bit.py](../../../../challenges/c470_hnp_boneh_venkatesan_8bit.py) |
| `C471` | Hnp Lsb Leakage Dimension Sweep (NCOP09) | attack | [c471_hnp_lsb_leakage_dimension_sweep.py](../../../../challenges/c471_hnp_lsb_leakage_dimension_sweep.py) |
| `C473` | Lagarias Odlyzko Knapsack Density (NCOP11) | attack | [c473_lagarias_odlyzko_knapsack_density.py](../../../../challenges/c473_lagarias_odlyzko_knapsack_density.py) |
| `C474` | Truncated Lcg Cvp State Recovery (NCOP12) | attack | [c474_truncated_lcg_cvp_state_recovery.py](../../../../challenges/c474_truncated_lcg_cvp_state_recovery.py) |
| `C477` | Usvp 0292 Transition (NCOP15) | attack | [c477_usvp_0292_transition.py](../../../../challenges/c477_usvp_0292_transition.py) |
| `C481` | Schnorr Partial Nonce Coppersmith (NCOP19) | attack | [c481_schnorr_partial_nonce_coppersmith.py](../../../../challenges/c481_schnorr_partial_nonce_coppersmith.py) |

## extra (4)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C459` | ECDSA Biased-Nonce HNP Grid (P-256 & P-384) using fpylll LLL. | model | [c459_hnp_fpylll_grid.py](../../../../challenges/c459_hnp_fpylll_grid.py) |
| `C460` | """ | attack | [c460_coppersmith.sage](../../../../challenges/c460_coppersmith.sage) |
| `C461` | LWE / SIS Scaling Ladder with fpylll BKZ (n = 20, 30, 40; q = 3329). | attack | [c461_lwe_bkz_ladder.py](../../../../challenges/c461_lwe_bkz_ladder.py) |
| `C462` | """ | attack | [c462_boneh_durfee.sage](../../../../challenges/c462_boneh_durfee.sage) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
