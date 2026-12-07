# Proper Challenges Results

Generated automatically by `challenges/run_all.py`.

| Script | Observed Output |
| :--- | :--- |
| `challenges/c1_c2a_verify.py` | `[PASS] C1: RSA-896 (896 bits): PASS (60.32 ms)` |
| `challenges/c1_c2a_verify.py` | `[PASS] C2A: RSA-250 (829 bits): PASS (35.41 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[INFO] C2B 35-bit (11 digits): 17183539171 -> 131101 x 131071 (0.25 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[INFO] C2B 48-bit (15 digits): 281475647799167 -> 16777259 x 16777213 (0.54 ms)` |
| `challenges/c2b_factoring_ladder.py` | `[INFO] C2B 60-bit (19 digits): 1152921470247108503 -> 1073741827 x 1073741789 (6.69 ms)` |
| `challenges/c3_batch_gcd.py` | `[SKIP] challenges/c3_batch_gcd.py: skipped in --fast mode` |
| `challenges/c4_wiener_sweep.py` | `[PASS] C4 Wiener (1024-bit, delta=0.20): 20/20 recovered (4.3 ms)` |
| `challenges/c4_wiener_sweep.py` | `[PASS] C4 Wiener (1024-bit, delta=0.25): 9/20 recovered (16.5 ms)` |
| `challenges/c4_wiener_sweep.py` | `[PASS] C4 Wiener (1024-bit, delta=0.28): 0/20 recovered (52.5 ms)` |
| `challenges/c4_wiener_sweep.py` | `[PASS] C4 Wiener (1024-bit, delta=0.30): 0/20 recovered (38.8 ms)` |
| `challenges/c4_wiener_sweep.py` | `[PASS] C4 Wiener (1024-bit, delta=0.33): 0/20 recovered (33.0 ms)` |
| `challenges/c4_wiener_sweep.py` | `[PASS] C4 Wiener (1024-bit, delta=0.40): 0/20 recovered (57.5 ms)` |
| `challenges/c5_hnp_fpylll_grid.py` | `[PASS] C5 P-256 (b=32, m= 14): 10/10 recovered (119.3 ms)` |
| `challenges/c5_hnp_fpylll_grid.py` | `[PASS] C5 P-256 (b= 0, m= 50): 0/10 recovered (5896.2 ms)` |
| `challenges/c6_ecdsa_nonce_reuse.py` | `[PASS] C6 P-256: recovered=1000/1000, neg_ctrl=0/1000 (577.9 ms)` |
| `challenges/c6_ecdsa_nonce_reuse.py` | `[PASS] C6 P-384: recovered=1000/1000, neg_ctrl=0/1000 (4836.7 ms)` |
| `challenges/c7_coppersmith.sage` | `[SKIP] challenges/c7_coppersmith.sage: skipped in --fast mode` |
| `challenges/c8_hastad_broadcast.py` | `[INFO] C8 Hastad (e=3, 2048-bit): unpadded=200/200, oaep_ctrl=0/200 (9820.4 ms)` |
| `challenges/c9_crt_fault.py` | `[PASS] C9 Bellcore CRT Fault (2048-bit): recovered=1000/1000, guarded_ctrl=0/1000 (11287.0 ms)` |
| `challenges/c10_bleichenbacher.py` | `[PASS] C10 Bleichenbacher (256-bit): 1/1 recovered | queries median=8640, max=8640 (1998.4 ms)` |
| `challenges/c11_ascad_pca.py` | `[INFO] C11 ASCAD 1st-Order CPA (2000 traces, byte=2): key_rank=97/256` |
| `challenges/c11_ascad_pca.py` | `[INFO] C11 ASCAD PCA-Template (50x2000 subsets): median_rank=186.0/256, shuffled_ctrl=144.5/256` |
| `challenges/c12_shor_and_resources.py` | `[PASS] C12 Shor Sim (N=15, a=7): 7/20 runs factored (152.4 ms)` |
| `challenges/c12_shor_and_resources.py` | `[PASS] C12 Shor Sim (N=21, a=2): 6/20 runs factored (119.1 ms)` |
| `challenges/c12_shor_and_resources.py` | `[PASS] C12 Shor Sim (N=35, a=2): 7/20 runs factored (58.6 ms)` |
| `challenges/c12_shor_and_resources.py` | `[PASS] C12 Shor State-Vector QFT (N=143, Q=1024): factored 11 x 13 (1.8 ms)` |
| `challenges/c12_shor_and_resources.py` | `[INFO] RSA-2048 Resource Estimate (Gidney & Ekerå, Quantum 5, 433, 2021): ~20M noisy qubits, ~8 hours.` |
| `challenges/c13_pqc_acvp.py` | `[INFO] C13 ML-KEM (FIPS 203 keyGen ACVP, src=a): 75/75 computed-and-matched (204.5 ms) [tests/fixtures/acvp: 3/3]` |
| `challenges/c13_pqc_acvp.py` | `[INFO] C13 ML-DSA (FIPS 204 keyGen ACVP, src=a): 75/75 computed-and-matched (627.0 ms) [tests/fixtures/acvp: 3/3]` |
| `challenges/c14_common_modulus.py` | `[PASS] C14 RSA Common Modulus (2048-bit, e1=65537, e2=17): 200/200 recovered, diffmod_ctrl=0/200 (364.2 ms)` |
| `challenges/c15_pohlig_hellman.py` | `[PASS] C15 Pohlig-Hellman (57-bit smooth p): 50/50 recovered, safeprime_ctrl=0/50 (30.0 ms)` |
| `challenges/c16_invalid_curve_ecdh.py` | `[PASS] C16 Invalid-Curve ECDH (5 primes, 15-bit): 10/10 recovered, valid_ctrl=0/10 (1.8 ms)` |
| `challenges/c17_aes_gcm_nonce_reuse.py` | `[PASS] C17 AES-GCM Nonce-Reuse: recovered GHASH H & forged valid tag, unique_nonce_ctrl=0/10 (23.6 ms)` |
| `challenges/c18_cbc_padding_oracle.py` | `[PASS] C18 AES-CBC Padding Oracle: 10/10 recovered, etm_ctrl=0/10 (512.2 ms)` |
| `challenges/c19_fermat_close_primes.py` | `[PASS] C19 Fermat Close-Prime (2048-bit): 10/10 factored, random_ctrl=0/10 (10165.3 ms)` |
| `challenges/c20_franklin_reiter.py` | `[PASS] C20 Franklin-Reiter (2048-bit, e=3): 50/50 recovered, unrelated_ctrl=0/50 (99.9 ms)` |
| `challenges/c21_mt19937_clone.py` | `[INFO] C21 MT19937 State Clone: 100/100 future 32-bit outputs predicted, csprng_ctrl=0/100 (17.23 ms)` |
| `challenges/c22_hash_length_extension.py` | `[INFO] C22 SHA-256 Length-Extension: 20/20 forged, hmac_ctrl=0/20 (8.61 ms)` |
| `challenges/c23_e3_sig_forgery.py` | `[INFO] C23 e=3 Sig Forgery (2048-bit): lax=20/20, strict_ctrl=0/20 (139.6 ms)` |
| `challenges/c24_lwe_bkz_ladder.py` | `[PASS] C24 LWE BKZ-20 (n=20, q=3329, sigma=1): 5/5 recovered (1414.6 ms)` |
| `challenges/c24_lwe_bkz_ladder.py` | `[PASS] C24 LWE Large-Noise Control (n=20, sigma=200): 0/5 recovered (1018.5 ms)` |
| `challenges/c24_lwe_bkz_ladder.py` | `[INFO] C24 LWE Dual Attack (n=12, m=24, q=3329): lwe_dist=50/50, unif_ctrl=14/50 (769.8 ms)` |
| `challenges/c25_sha1_space_probes.py` | `[INFO] C25 Space Probes: diff(1r=2.9/32, 80r=80.4/160) | ANF deg(1r=6, 4r=8/8) | Grover(N=1024)=25 iters, p=0.999, ctrl_p=0.0010 (133.1 ms)` |
| `challenges/c26_boneh_durfee.sage` | `[PASS] C26 Boneh-Durfee (512-bit, delta=0.27): 3/3 recovered, full_d_ctrl=0/3 (21973.9 ms)` |
| `challenges/c27_kocher_timing.py` | `[PASS] C27 Kocher Timing (521-bit modexp): hw=1=1270 ns vs hw=16=35336 ns (ratio=27.82x), 9/16 bits recovered, ct_kernel_ratio=0.94x` |
| `challenges/c28_ecdsa_lcg_nonces.py` | `[PASS] C28 ECDSA LCG Nonces (P-256, 3 sigs): 10/10 recovered, csprng_ctrl=0/10 (96.2 ms)` |
| `challenges/c29_cayley_tensor_qubit.py` | `[INFO] C29 Cayley Tensor-Cell Qubit (12q, numpy-cpu): unitary_err=6.7e-16, grover_p=0.9999, quant_err=9.4e-04, symp_err=0.0e+00, e8=240, leech=196560, q8_drift=3.80/64 (24.3 ms)` |
