# Chapter 1 · `RSA` — RSA and integer factorisation

**Volume II** · chapter 1 of 4 · block `RSA` · `C326`–`C441` · 116 items

Domain as the registry defines it: RSA and integer factorisation.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/RSA_FACTORING_AND_LATTICES.md](../../../../docs/RSA_FACTORING_AND_LATTICES.md)

Tiers present: easy 13 · medium 59 · hard 31 · advanced 12 · extra 1

Tiers absent: none

Kind: attack 66 · model 50

## easy (13)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C326` | Bleichenbacher Million-Message Interval Shrinkage | model | [c326_rsa_bleichenbacher_million_msg_interval_shrink.py](../../../../challenges/c326_rsa_bleichenbacher_million_msg_interval_shrink.py) |
| `C327` | RSA Cryptographic Accumulator Missing Proof-of-Exponentiation Check | model | [c327_accumulators_rsa_missing_coprime_poe.py](../../../../challenges/c327_accumulators_rsa_missing_coprime_poe.py) |
| `C328` | C328 [MODEL]: PKCS#11 HSM `CKA_EXTRACTABLE=False` & `CKA_SENSITIVE=True` Policy Guard. | model | [c328_pkcs11_cka_extractable_policy_guard.py](../../../../challenges/c328_pkcs11_cka_extractable_policy_guard.py) |
| `C329` | RSA PKCS#1 v1.5 Bleichenbacher padding oracle attack. | model | [c329_rsa_pkcs1_padding_oracle.py](../../../../challenges/c329_rsa_pkcs1_padding_oracle.py) |
| `C330` | RSA sliding-window Flush+Reload side-channel attack. | model | [c330_rsa_sliding_window_flush_reload.py](../../../../challenges/c330_rsa_sliding_window_flush_reload.py) |
| `C331` | UTF-8 overlong encoding path-traversal attack. | model | [c331_utf8_overlong_encoding_traversal.py](../../../../challenges/c331_utf8_overlong_encoding_traversal.py) |
| `C332` | ROCA (CVE-2017-15361) weak-prime fingerprint detection. | model | [c332_roca_weak_prime_fingerprint.py](../../../../challenges/c332_roca_weak_prime_fingerprint.py) |
| `C333` | RSA partial key exposure (d LSBs) attack. | model | [c333_rsa_partial_key_exposure.py](../../../../challenges/c333_rsa_partial_key_exposure.py) |
| `C334` | Manger's RSA-OAEP B-oracle attack vs constant-time uniform error. | model | [c334_manger_oaep_b_oracle.py](../../../../challenges/c334_manger_oaep_b_oracle.py) |
| `C335` | RSA small CRT exponent dp factoring attack. | model | [c335_rsa_small_crt_dp_exponent.py](../../../../challenges/c335_rsa_small_crt_dp_exponent.py) |
| `C414` | Fermat Imbalance 2Pow20 (NRSA01) | attack | [c414_fermat_imbalance_2pow20.py](../../../../challenges/c414_fermat_imbalance_2pow20.py) |
| `C439` | Rsa Crt Glitch Unknown Message (NRSA26) | attack | [c439_rsa_crt_glitch_unknown_message.py](../../../../challenges/c439_rsa_crt_glitch_unknown_message.py) |
| `C440` | Bleichenbacher 06 Nonzero Prefix (NRSA27) | attack | [c440_bleichenbacher_06_nonzero_prefix.py](../../../../challenges/c440_bleichenbacher_06_nonzero_prefix.py) |

## medium (59)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C336` | C336 (RSA-896) and C2A (RSA-250) Published Factorization Verification. | model | [c336_c2a_verify.py](../../../../challenges/c336_c2a_verify.py) |
| `C337` | Scaled RSA Factoring Ladder (Pollard's rho + Brent) across 35-bit, 48-bit, and 60-bit semiprimes. | model | [c337_factoring_ladder.py](../../../../challenges/c337_factoring_ladder.py) |
| `C338` | Shared-Prime Key Corpus (Batch GCD via Product Tree & Remainder Tree). | model | [c338_batch_gcd.py](../../../../challenges/c338_batch_gcd.py) |
| `C339` | Wiener Small-d Attack Sweep across delta in {0.20, 0.25, 0.28, 0.30, 0.33, 0.40}. | model | [c339_wiener_sweep.py](../../../../challenges/c339_wiener_sweep.py) |
| `C340` | RSA-PSS Randomized Salt vs PKCS#1 v1.5 Deterministic Signature Comparison. | model | [c340_rsa_pss_vs_pkcs1v15.py](../../../../challenges/c340_rsa_pss_vs_pkcs1v15.py) |
| `C341` | RSA Small-d Boundary Summary (Wiener 0.25 vs Boneh-Durfee 0.292). | model | [c341_wiener_vs_bd_boundary.py](../../../../challenges/c341_wiener_vs_bd_boundary.py) |
| `C342` | Pollard's Rho Discrete-Log Attack (Floyd Cycle-Finding). | model | [c342_pollard_rho_dlog.py](../../../../challenges/c342_pollard_rho_dlog.py) |
| `C343` | RSA PKCS#1 v1.5 Cross-Mode Padding Confusion (0x00 0x02 vs 0x00 0x01). | model | [c343_rsa_cross_mode_confusion.py](../../../../challenges/c343_rsa_cross_mode_confusion.py) |
| `C344` | RSA e=3 Low-Message Cube-Root Attack (Single Ciphertext, No Broadcast). | attack | [c344_rsa_e3_low_msg.py](../../../../challenges/c344_rsa_e3_low_msg.py) |
| `C345` | RSA-PSS Salt Length (salt_length=0 Deterministic vs MAX_LENGTH) | model | [c345_rsa_pss_salt_length.py](../../../../challenges/c345_rsa_pss_salt_length.py) |
| `C346` | RSA-OAEP Label Context Binding | model | [c346_rsa_oaep_label_binding.py](../../../../challenges/c346_rsa_oaep_label_binding.py) |
| `C347` | RSA-2048 OAEP IND-CPA Randomization & Ciphertext Tamper Rejection | model | [c347_rsa_oaep_ind_cpa.py](../../../../challenges/c347_rsa_oaep_ind_cpa.py) |
| `C348` | Dixon's Random Squares Factoring Attack | model | [c348_dixon_random_squares.py](../../../../challenges/c348_dixon_random_squares.py) |
| `C349` | Multi-Target RSA Shared-Prime GCD Corpus Attack (50 Keys) | attack | [c349_rsa_common_prime_multi_target.py](../../../../challenges/c349_rsa_common_prime_multi_target.py) |
| `C350` | RSA Degenerate Exponent (e = 1) Trivial Encryption & Signature Forgery | attack | [c350_rsa_degenerate_e1.py](../../../../challenges/c350_rsa_degenerate_e1.py) |
| `C351` | Multi-Prime RSA (N = p*q*r) Shared-Factor GCD Corpus Recovery | attack | [c351_rsa_multi_prime_shared_factor.py](../../../../challenges/c351_rsa_multi_prime_shared_factor.py) |
| `C352` | RSA Shared-Prime Cross-Key Private-Exponent Recovery | attack | [c352_rsa_reused_prime_different_e.py](../../../../challenges/c352_rsa_reused_prime_different_e.py) |
| `C353` | ROCA (CVE-2017-15361) Primorial-Structured RSA Prime Factoring | model | [c353_roca_primorial_factoring.py](../../../../challenges/c353_roca_primorial_factoring.py) |
| `C354` | Noise-Resilient Bleichenbacher / ROBOT Padding Oracle Attack | model | [c354_noisy_robot_bleichenbacher_oracle.py](../../../../challenges/c354_noisy_robot_bleichenbacher_oracle.py) |
| `C355` | RSA Small CRT Exponent (d_p) Factorization via Fermat-GCD Search | model | [c355_rsa_small_crt_dp_gcd.py](../../../../challenges/c355_rsa_small_crt_dp_gcd.py) |
| `C356` | RSA Partial Key Exposure — Recovering Private Exponent `d` from Top Half of `d` | model | [c356_rsa_partial_key_msb_d.py](../../../../challenges/c356_rsa_partial_key_msb_d.py) |
| `C357` | Blind-RSA (RFC 9474) Unlinkability Break on Blinding-Factor Reuse | model | [c357_blind_rsa_factor_reuse_link.py](../../../../challenges/c357_blind_rsa_factor_reuse_link.py) |
| `C358` | TLS 1.2 DROWN Cross-Protocol Shared-RSA-Key Oracle Decryption | model | [c358_drown_cross_protocol_rsa.py](../../../../challenges/c358_drown_cross_protocol_rsa.py) |
| `C359` | RSA-OAEP Manger's Attack with Noisy (>= B) Timing Oracle | model | [c359_noisy_manger_oaep_oracle.py](../../../../challenges/c359_noisy_manger_oaep_oracle.py) |
| `C360` | Proactive Secret Sharing (PSS) Missing Zero-Constant Refresh Check | model | [c360_pss_zero_constant_refresh.py](../../../../challenges/c360_pss_zero_constant_refresh.py) |
| `C361` | RSA Key Reuse Across Signing & Decryption — Blinding Decryption Oracle | model | [c361_rsa_sign_decrypt_key_reuse.py](../../../../challenges/c361_rsa_sign_decrypt_key_reuse.py) |
| `C362` | Embedded IoT Shared-Entropy RSA Multi-Target Batch-GCD Recovery | model | [c362_iot_batch_gcd_shared_prime.py](../../../../challenges/c362_iot_batch_gcd_shared_prime.py) |
| `C363` | RSA-PKCS#1 v1.5 Bleichenbacher Adaptive `s_i` Interval-Narrowing Step | model | [c363_bleichenbacher_si_narrowing.py](../../../../challenges/c363_bleichenbacher_si_narrowing.py) |
| `C364` | RSA Factoring `(N, e, d) -> (p, q)` via Miller-Rabin Square-Root Extraction | model | [c364_rsa_d_to_pq_miller_rabin.py](../../../../challenges/c364_rsa_d_to_pq_miller_rabin.py) |
| `C365` | RSA-OAEP Ignored Label (`lHash`) Cross-Context Ciphertext Confusion | model | [c365_rsa_oaep_label_confusion.py](../../../../challenges/c365_rsa_oaep_label_confusion.py) |
| `C366` | Imbalanced RSA Primes (`p << q`) Fast Pollard-Rho Factoring Exposure | model | [c366_rsa_imbalanced_prime_rho.py](../../../../challenges/c366_rsa_imbalanced_prime_rho.py) |
| `C367` | RSA-PKCS#1 v1.5 Missing Minimum Padding-Length Check (`len(PS) >= 8`) | attack | [c367_rsa_pkcs1_short_ps_check.py](../../../../challenges/c367_rsa_pkcs1_short_ps_check.py) |
| `C368` | RSA Multi-Recipient Common-Modulus Bezout Recovery (`gcd(e_1, e_2) = 1`) | model | [c368_rsa_common_modulus_bezout.py](../../../../challenges/c368_rsa_common_modulus_bezout.py) |
| `C369` | Blind RSA Homomorphic Multiplicative Forgery vs. RFC 9474 RSABSSA | model | [c369_blind_rsa_unblinded_factor_oracle_forgery.py](../../../../challenges/c369_blind_rsa_unblinded_factor_oracle_forgery.py) |
| `C370` | RSA 2048-bit Small-d Continued-Fraction Factoring (Wiener) | model | [c370_rsa_wiener_large_e_continued_fractions.py](../../../../challenges/c370_rsa_wiener_large_e_continued_fractions.py) |
| `C371` | Pollard's Kangaroo (Lambda) Bounded-Range Discrete Logarithm | model | [c371_pollard_kangaroo_bounded_dlog.py](../../../../challenges/c371_pollard_kangaroo_bounded_dlog.py) |
| `C372` | Williams' p+1 Factoring via Lucas Sequences | model | [c372_williams_p_plus_1_lucas_factoring.py](../../../../challenges/c372_williams_p_plus_1_lucas_factoring.py) |
| `C373` | Rabin Cryptosystem Chosen-Ciphertext Square-Root Factoring | model | [c373_rsa_rabin_chosen_ciphertext_root_factoring.py](../../../../challenges/c373_rsa_rabin_chosen_ciphertext_root_factoring.py) |
| `C374` | Bleichenbacher '06 — Forging RSA-2048 Signatures with Just a Cube Root | model | [c374_rsa_bleichenbacher_06_cube_root_forge.py](../../../../challenges/c374_rsa_bleichenbacher_06_cube_root_forge.py) |
| `C375` | Decrypting RSA Using ONLY a 1-Bit "Is Plaintext Even or Odd?" Oracle | model | [c375_rsa_parity_lsb_binary_search_decrypt.py](../../../../challenges/c375_rsa_parity_lsb_binary_search_decrypt.py) |
| `C376` | DROWN Cross-Protocol SSLv2 Bleichenbacher Key Reuse Attack | model | [c376_tls_drown_sslv2_bleichenbacher_cross_protocol.py](../../../../challenges/c376_tls_drown_sslv2_bleichenbacher_cross_protocol.py) |
| `C377` | FREAK (CVE-2015-0204) Export RSA Downgrade & Ephemeral Key Factoring | model | [c377_tls_freak_export_rsa_512_factoring.py](../../../../challenges/c377_tls_freak_export_rsa_512_factoring.py) |
| `C378` | PKCS#11 HSM CKA_WRAP + CKA_DECRYPT Key-Extraction Conflict | model | [c378_hsm_pkcs11_cka_extractable_wrap_leak.py](../../../../challenges/c378_hsm_pkcs11_cka_extractable_wrap_leak.py) |
| `C379` | PKCS#11 HSM `C_WrapKey` Attribute-Conflict Key Extraction Oracle | model | [c379_pkcs11_hsm_wrap_key_attribute_oracle.py](../../../../challenges/c379_pkcs11_hsm_wrap_key_attribute_oracle.py) |
| `C380` | RSA-CRT qinv fault leak (gcd(sig^e - m, n) -> p) vs post-sign verify. | attack | [c380_rsa_crt_qinv_sign_leak_attack.py](../../../../challenges/c380_rsa_crt_qinv_sign_leak_attack.py) |
| `C381` | PKCS#1 v1.5 DigestInfo ASN.1 NULL-parameter injection attack. | attack | [c381_pkcs1_digestinfo_null_injection_attack.py](../../../../challenges/c381_pkcs1_digestinfo_null_injection_attack.py) |
| `C382` | RSA multi-prime unbalanced factor attack. | attack | [c382_rsa_multiprime_unbalanced_factor_attack.py](../../../../challenges/c382_rsa_multiprime_unbalanced_factor_attack.py) |
| `C383` | RSA-PSS zero-salt deterministic signature vs random-salt PSS guard. | attack | [c383_rsa_pss_zero_salt_deterministic_attack.py](../../../../challenges/c383_rsa_pss_zero_salt_deterministic_attack.py) |
| `C384` | IoT batch-GCD shared-prime RSA factoring attack. | attack | [c384_iot_batch_gcd_shared_prime_attack.py](../../../../challenges/c384_iot_batch_gcd_shared_prime_attack.py) |
| `C385` | RSA shared-prime weak RNG factoring attack. | attack | [c385_rsa_shared_prime_weak_rng_attack.py](../../../../challenges/c385_rsa_shared_prime_weak_rng_attack.py) |
| `C386` | RSA e=3 unpadded cube-root attack vs RSA-OAEP padding. | attack | [c386_rsa_e3_cube_root_unpadded_attack.py](../../../../challenges/c386_rsa_e3_cube_root_unpadded_attack.py) |
| `C415` | Lehman 40Digit (NRSA02) | attack | [c415_lehman_40digit.py](../../../../challenges/c415_lehman_40digit.py) |
| `C416` | Squfof 50Digit (NRSA03) | attack | [c416_squfof_50digit.py](../../../../challenges/c416_squfof_50digit.py) |
| `C417` | Cfrac 60Digit (NRSA04) | attack | [c417_cfrac_60digit.py](../../../../challenges/c417_cfrac_60digit.py) |
| `C419` | Pollard Rho Brent 80Digit (NRSA06) | attack | [c419_pollard_rho_brent_80digit.py](../../../../challenges/c419_pollard_rho_brent_80digit.py) |
| `C421` | Williams Pp1 Lucas (NRSA08) | attack | [c421_williams_pp1_lucas.py](../../../../challenges/c421_williams_pp1_lucas.py) |
| `C424` | Index Calculus Gf P 40Bit (NRSA11) | attack | [c424_index_calculus_gf_p_40bit.py](../../../../challenges/c424_index_calculus_gf_p_40bit.py) |
| `C435` | Multiprime Unbalanced R4 (NRSA22) | attack | [c435_multiprime_unbalanced_r4.py](../../../../challenges/c435_multiprime_unbalanced_r4.py) |
| `C441` | Roca Fingerprint Bloom 1E5 (NRSA28) | attack | [c441_roca_fingerprint_bloom_1e5.py](../../../../challenges/c441_roca_fingerprint_bloom_1e5.py) |

## hard (31)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C387` | RSA Common Modulus Attack (2048-bit, 200 seeded trials). | attack | [c387_common_modulus.py](../../../../challenges/c387_common_modulus.py) |
| `C388` | Fermat's Close-Prime RSA Factorization (2048-bit, \\|p - q\\| < 2^520, 20 seeded trials). | attack | [c388_fermat_close_primes.py](../../../../challenges/c388_fermat_close_primes.py) |
| `C389` | Bleichenbacher e=3 Signature Forgery (Lax PKCS#1 v1.5 Verifier, 2048-bit). | attack | [c389_e3_sig_forgery.py](../../../../challenges/c389_e3_sig_forgery.py) |
| `C390` | Weak-PRNG RSA Shared-Prime Keygen Attack. | attack | [c390_weak_prng_rsa.py](../../../../challenges/c390_weak_prng_rsa.py) |
| `C391` | Textbook RSA Multiplicative Homomorphism & Existential Signature Forgery. | attack | [c391_textbook_rsa_homomorphism.py](../../../../challenges/c391_textbook_rsa_homomorphism.py) |
| `C392` | RSA-OAEP Manger's Attack (1-Bit >= B Oracle) vs Uniform-Error Control. | attack | [c392_manger_oracle.py](../../../../challenges/c392_manger_oracle.py) |
| `C393` | RSA-CRT Prime Recovery from Leaked d_p Only. | attack | [c393_rsa_leaked_dp.py](../../../../challenges/c393_rsa_leaked_dp.py) |
| `C394` | Pollard's p - 1 Smooth-Prime RSA Factoring. | attack | [c394_pollard_p_minus_1.py](../../../../challenges/c394_pollard_p_minus_1.py) |
| `C395` | Williams' p + 1 Smooth-Order RSA Factoring (Lucas Sequences). | attack | [c395_williams_p_plus_1.py](../../../../challenges/c395_williams_p_plus_1.py) |
| `C396` | Lenstra Elliptic-Curve Method (ECM) Small-Factor Extraction. | attack | [c396_lenstra_ecm.py](../../../../challenges/c396_lenstra_ecm.py) |
| `C397` | Textbook RSA Unconstrained Blind-Signature Forgery | attack | [c397_rsa_blind_sig_forgery.py](../../../../challenges/c397_rsa_blind_sig_forgery.py) |
| `C398` | RSA Factoring from Leaked (N, e, d) via Square-Root of Unity | attack | [c398_rsa_leaked_d_factoring.py](../../../../challenges/c398_rsa_leaked_d_factoring.py) |
| `C399` | Rabin (e = 2) Chosen-Ciphertext Factoring Attack | attack | [c399_rabin_cca_factoring.py](../../../../challenges/c399_rabin_cca_factoring.py) |
| `C400` | RSA-2048 Closed-Form Factoring from Leaked phi(N) | attack | [c400_rsa_leaked_phi_factoring.py](../../../../challenges/c400_rsa_leaked_phi_factoring.py) |
| `C401` | Pollard's p-1 Factoring on B-Smooth RSA Primes | attack | [c401_pollard_pm1_factoring.py](../../../../challenges/c401_pollard_pm1_factoring.py) |
| `C402` | Pollard's Rho Discrete Logarithm (Floyd Cycle Detection) | attack | [c402_pollard_rho_dlog.py](../../../../challenges/c402_pollard_rho_dlog.py) |
| `C403` | RSA e=3 Unpadded Small-Message Cube-Root Recovery | attack | [c403_rsa_small_m_cuberoot.py](../../../../challenges/c403_rsa_small_m_cuberoot.py) |
| `C404` | RSA-CRT dp/dq Fault-Injection Key Recovery | attack | [c404_rsa_crt_dp_dq_mismatch.py](../../../../challenges/c404_rsa_crt_dp_dq_mismatch.py) |
| `C405` | RSA Small CRT Exponent (dp) Factoring Attack | attack | [c405_rsa_small_crt_dp.py](../../../../challenges/c405_rsa_small_crt_dp.py) |
| `C406` | Bleichenbacher '06 RSA e=3 Signature Forgery (Trailing Garbage) | attack | [c406_rsa_pkcs1v15_bleichenbacher_06_cube.py](../../../../challenges/c406_rsa_pkcs1v15_bleichenbacher_06_cube.py) |
| `C407` | Unpadded RSA Chosen-Ciphertext Multiplicative Blinding Attack | attack | [c407_rsa_malleable_unpadded_multiply.py](../../../../challenges/c407_rsa_malleable_unpadded_multiply.py) |
| `C408` | Generalized Fermat Factoring on Small-Ratio Primes (p ~ k*q) | attack | [c408_rsa_fermat_imbalanced_shift.py](../../../../challenges/c408_rsa_fermat_imbalanced_shift.py) |
| `C409` | RSA Wiener Continued-Fraction Recovery on 512-bit Small-d Keys | attack | [c409_rsa_wiener_small_d_512.py](../../../../challenges/c409_rsa_wiener_small_d_512.py) |
| `C410` | RSA e=3 Bleichenbacher'06 Cube-Root Signature Forgery with Trailing Garbage | attack | [c410_rsa_e3_bleichenbacher_suffix.py](../../../../challenges/c410_rsa_e3_bleichenbacher_suffix.py) |
| `C411` | RSA-OAEP MGF1 label/truncation mismatch attack. | attack | [c411_rsa_oaep_mgf1_truncation_attack.py](../../../../challenges/c411_rsa_oaep_mgf1_truncation_attack.py) |
| `C420` | Pollard Pm1 Stage2 Sweep (NRSA07) | attack | [c420_pollard_pm1_stage2_sweep.py](../../../../challenges/c420_pollard_pm1_stage2_sweep.py) |
| `C425` | Nfs Polynomial Selection Murphy (NRSA12) | attack | [c425_nfs_polynomial_selection_murphy.py](../../../../challenges/c425_nfs_polynomial_selection_murphy.py) |
| `C428` | Implicit Factorization Lsb (NRSA15) | attack | [c428_implicit_factorization_lsb.py](../../../../challenges/c428_implicit_factorization_lsb.py) |
| `C429` | Approximate Common Divisor Dghv (NRSA16) | attack | [c429_approximate_common_divisor_dghv.py](../../../../challenges/c429_approximate_common_divisor_dghv.py) |
| `C434` | Takagi Multipower Rsa (NRSA21) | attack | [c434_takagi_multipower_rsa.py](../../../../challenges/c434_takagi_multipower_rsa.py) |
| `C436` | Shared Prime Sign Encrypt Ca (NRSA23) | attack | [c436_shared_prime_sign_encrypt_ca.py](../../../../challenges/c436_shared_prime_sign_encrypt_ca.py) |

## advanced (12)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C412` | Bleichenbacher (1998) PKCS#1 v1.5 Padding-Oracle Attack (1024-bit RSA). | model | [c412_bleichenbacher.py](../../../../challenges/c412_bleichenbacher.py) |
| `C413` | RSA LSB / Parity Oracle Attack (1024-bit RSA). | model | [c413_rsa_lsb_oracle.py](../../../../challenges/c413_rsa_lsb_oracle.py) |
| `C418` | Mpqs 100Digit (NRSA05) | attack | [c418_mpqs_100digit.py](../../../../challenges/c418_mpqs_100digit.py) |
| `C422` | Ecm Stage2 120Bit Factor (NRSA09) | attack | [c422_ecm_stage2_120bit_factor.py](../../../../challenges/c422_ecm_stage2_120bit_factor.py) |
| `C426` | Incremental Batch Gcd 1E5 (NRSA13) | attack | [c426_incremental_batch_gcd_1e5.py](../../../../challenges/c426_incremental_batch_gcd_1e5.py) |
| `C427` | Implicit Factorization Msb (NRSA14) | attack | [c427_implicit_factorization_msb.py](../../../../challenges/c427_implicit_factorization_msb.py) |
| `C430` | Common Modulus Linear Padding (NRSA17) | attack | [c430_common_modulus_linear_padding.py](../../../../challenges/c430_common_modulus_linear_padding.py) |
| `C431` | Hastad Linear Padding Multivariate (NRSA18) | attack | [c431_hastad_linear_padding_multivariate.py](../../../../challenges/c431_hastad_linear_padding_multivariate.py) |
| `C432` | Coppersmith Unknown Prefix Suffix (NRSA19) | attack | [c432_coppersmith_unknown_prefix_suffix.py](../../../../challenges/c432_coppersmith_unknown_prefix_suffix.py) |
| `C433` | Boneh Durfee Herrmann May Sublattice (NRSA20) | attack | [c433_boneh_durfee_herrmann_may_sublattice.py](../../../../challenges/c433_boneh_durfee_herrmann_may_sublattice.py) |
| `C437` | Boneh Durfee Frankel Partial D (NRSA24) | attack | [c437_boneh_durfee_frankel_partial_d.py](../../../../challenges/c437_boneh_durfee_frankel_partial_d.py) |
| `C438` | Partial Key Exposure Lsb P (NRSA25) | attack | [c438_partial_key_exposure_lsb_p.py](../../../../challenges/c438_partial_key_exposure_lsb_p.py) |

## extra (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C423` | Gnfs Cost Model 60Digit (NRSA10) | attack | [c423_gnfs_cost_model_60digit.py](../../../../challenges/c423_gnfs_cost_model_60digit.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
