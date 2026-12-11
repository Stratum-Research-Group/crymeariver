import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import exponential_bypass_methods as ebm
import kernels_ctypes as kc
import pca_analysis as pca
import rsa896_3k3_challenges as rsa_ch


def test_rsa896_factors():
    assert rsa_ch.RSA_896_P * rsa_ch.RSA_896_Q == rsa_ch.RSA_896_N


def test_wiener_attack():
    p, q = 1000000007, 1000000009
    n, phi = p * q, (p - 1) * (q - 1)
    d = 17
    e = pow(d, -1, phi)
    assert rsa_ch.wiener_attack(e, n) == d


def test_shor_and_sieve():
    assert ebm.qft_period_find(7, 15) == 4
    p, q = ebm.smooth_relation_factor(131071 * 131101, bound=250)
    assert p * q == 131071 * 131101


def test_ctypes_kernels():
    assert kc.pow_mod64_ct(7, 4, 15) == 1
    assert kc.tonelli_shanks(10, 13) in (6, 7)


def test_pca():
    proj, exp = pca.pca_fit_transform([[1.0, 2.0], [2.0, 4.0], [3.0, 6.0]], n_components=1)
    assert len(proj) == 3 and exp[0] > 0.99


def test_residual_demos():
    import residual_attacks_and_solutions as ras
    ras.demo_bellcore_crt_fault()
    ras.demo_oaep_vs_pkcs1v15()
    ras.demo_ecdsa_malleability()


def test_p384_hnp_32bit():
    import random
    import p384_hnp_challenge as hnp
    from cryptography.hazmat.primitives.asymmetric import ec
    for s in (1001, 1002):
        d = random.Random(s).randrange(1, hnp.P384_N)
        priv = ec.derive_private_key(d, ec.SECP384R1())
        sigs = hnp.generate_biased_signatures(priv, 20, 32)
        assert hnp.solve_hnp(sigs, 32) == d


def test_p384_hnp_24bit():
    import random
    import p384_hnp_challenge as hnp
    from cryptography.hazmat.primitives.asymmetric import ec
    d = random.Random(2026).randrange(1, hnp.P384_N)
    priv = ec.derive_private_key(d, ec.SECP384R1())
    sigs = hnp.generate_biased_signatures(priv, 22, 24)
    assert hnp.solve_hnp(sigs, 24) == d


def test_proper_challenges_smoke():
    import challenges.c336_c2a_verify as c1
    import challenges.c337_factoring_ladder as c2b
    assert c1.verify_rsa("C234", c1.RSA_896_N, c1.RSA_896_P, c1.RSA_896_Q, 896)["status"] == "PASS"
    assert c2b.pollard_rho_brent(131071 * 131101, seed=42) in (131071, 131101)


def test_pqc_acvp():
    import pytest
    import challenges.c444_pqc_acvp as c13
    res = c13.main()
    if isinstance(res, dict) and res.get("skipped"):
        pytest.skip("kyber-py / dilithium-py not installed")


def test_c11_ascad_smoke():
    import challenges.c1114_ascad_pca as c11
    res = c11.main()
    assert res is not None, "data/ASCAD.h5 missing"
    med_real, med_ctrl = res
    assert med_real > 80 and med_ctrl > 80


def test_c14_to_c23_smoke():
    import challenges.c387_common_modulus as c14
    import challenges.c566_pohlig_hellman as c15
    import challenges.c567_invalid_curve_ecdh as c16
    import challenges.c300_aes_gcm_nonce_reuse as c17
    import challenges.c46_cbc_padding_oracle as c18
    import challenges.c388_fermat_close_primes as c19
    import challenges.c449_franklin_reiter as c20
    import challenges.c91_mt19937_clone as c21
    import challenges.c157_hash_length_extension as c22
    import challenges.c389_e3_sig_forgery as c23
    import challenges.c131_sha1_space_probes as c25
    c14.main()
    c15.main()
    c16.main()
    c17.main()
    c18.main()
    c19.main()
    c20.main()
    c21.main()
    c22.main()
    c23.main()
    c25.main()


def test_c24_to_c28_smoke():
    import challenges.c461_lwe_bkz_ladder as c24
    import challenges.c1109_kocher_timing as c27
    import challenges.c568_ecdsa_lcg_nonces as c28
    c24.main()
    c27.main()
    c28.main()


def test_c25_space_probes():
    import challenges.c131_sha1_space_probes as c25
    c25.main()


def test_c29_cayley_tensor_qubit():
    import challenges.c683_cayley_tensor_qubit as c29
    c29.main()


def test_c30_babai_cvp():
    import challenges.c450_babai_cvp as c30
    c30.main()


def test_c31_lwe_babai_cvp():
    import challenges.c451_lwe_babai_cvp as c31
    c31.main()


def test_c32_bleichenbacher_fft_ecdsa():
    import challenges.c589_bleichenbacher_fft_ecdsa as c32
    c32.main()


def test_c34_to_c36_smoke():
    import challenges.c413_rsa_lsb_oracle as c34
    import challenges.c24_cbc_bitflip as c35
    import challenges.c496_ecdsa_malleability as c36
    c34.main()
    c35.main()
    c36.main()


def test_c37_to_c40_smoke():
    import challenges.c452_hastad_e5 as c37
    import challenges.c569_dh_small_subgroup as c38
    import challenges.c249_aes_ctr_nonce_reuse as c39
    import challenges.c189_weak_kdf_vs_pbkdf2 as c40
    c37.main()
    c38.main()
    c39.main()
    c40.main()


def test_c41_to_c44_smoke():
    import challenges.c390_weak_prng_rsa as c41
    import challenges.c25_aes_ecb_distinguisher as c42
    import challenges.c1110_hmac_timing as c43
    import challenges.c886_shamir_feldman_vss as c44
    c41.main()
    c42.main()
    c43.main()
    c44.main()


def test_c45_to_c48_smoke():
    import challenges.c301_chacha20_poly1305_nonce_reuse as c45
    import challenges.c1059_rsa_blinding as c46
    import challenges.c570_schnorr_rogue_key as c47
    import challenges.c497_x25519_small_order as c48
    c45.main()
    c46.main()
    c47.main()
    c48.main()


def test_c49_to_c52_smoke():
    import challenges.c190_merkle_second_preimage as c49
    import challenges.c191_jwt_key_confusion as c50
    import challenges.c498_dh_mitm_vs_signed_ecdhe as c51
    import challenges.c192_hkdf_domain_separation as c52
    c49.main()
    c50.main()
    c51.main()
    c52.main()


def test_c53_to_c56_smoke():
    import challenges.c1123_crt_fault_native_guard as c53
    import challenges.c250_aes_gcm_non96_iv as c54
    import challenges.c391_textbook_rsa_homomorphism as c55
    import challenges.c887_shamir_biased_coeff as c56
    c53.main()
    c54.main()
    c55.main()
    c56.main()


def test_c57_to_c60_smoke():
    import challenges.c340_rsa_pss_vs_pkcs1v15 as c57
    import challenges.c251_chacha20_nonce_reuse as c58
    import challenges.c1060_ct_sbox_lookup as c59
    import challenges.c499_ed25519_context_sep as c60
    c57.main()
    c58.main()
    c59.main()
    c60.main()


def test_c61_to_c64_smoke():
    import challenges.c1111_ct_memcmp as c61
    import challenges.c392_manger_oracle as c62
    import challenges.c500_x25519_clamping as c63
    import challenges.c571_hybrid_x25519_mlkem as c64
    c61.main()
    c62.main()
    c63.main()
    c64.main()


def test_c65_to_c68_smoke():
    import challenges.c1061_ct_select_u64 as c65
    import challenges.c252_siv_nonce_misuse_resistant as c66
    import challenges.c572_hybrid_ed25519_mldsa as c67
    import challenges.c341_wiener_vs_bd_boundary as c68
    c65.main()
    c66.main()
    c67.main()
    c68.main()


def test_c69_to_c72_smoke():
    import challenges.c342_pollard_rho_dlog as c69
    import challenges.c125_birthday_collision as c70
    import challenges.c193_cbcmac_forgery as c71
    import challenges.c393_rsa_leaked_dp as c72
    c69.main()
    c70.main()
    c71.main()
    c72.main()


def test_c73_to_c76_smoke():
    import challenges.c394_pollard_p_minus_1 as c73
    import challenges.c395_williams_p_plus_1 as c74
    import challenges.c396_lenstra_ecm as c75
    import challenges.c1062_ct_cswap_u64 as c76
    c73.main()
    c74.main()
    c75.main()
    c76.main()


def test_c77_to_c80_smoke():
    import challenges.c1168_suite_pca_telemetry as c77
    import challenges.c453_hastad_linear_scale as c78
    import challenges.c302_aes_gcm_multiblock_aad as c79
    import challenges.c1063_ct_add_sub_mod64 as c80
    c77.main()
    c78.main()
    c79.main()
    c80.main()


def test_c81_to_c84_smoke():
    import challenges.c1064_ct_mul_inv_mod64 as c81
    import challenges.c343_rsa_cross_mode_confusion as c82
    import challenges.c888_elgamal_malleability_reuse as c83
    import challenges.c132_sha3_sponge_immunity as c84
    c81.main()
    c82.main()
    c83.main()
    c84.main()


def test_c85_to_c88_smoke():
    import challenges.c889_paillier_malleability as c85
    import challenges.c1124_crt_fault_vs_native as c86
    import challenges.c181_scrypt_vs_sha256 as c87
    import challenges.c1065_ct_eq_lt_u64 as c88
    c85.main()
    c86.main()
    c87.main()
    c88.main()


def test_c89_to_c94_smoke():
    import challenges.c1066_ct_zero_nonzero as c89
    import challenges.c344_rsa_e3_low_msg as c90
    import challenges.c501_forward_secrecy_ecdhe as c91
    import challenges.c253_chacha20_aad_tag_integrity as c92
    import challenges.c502_ed25519_batch_verify as c93
    import challenges.c194_hkdf_entropy_extract as c94
    c89.main()
    c90.main()
    c91.main()
    c92.main()
    c93.main()
    c94.main()


def test_c95_to_c100_smoke():
    import challenges.c1067_ct_memzero as c95
    import challenges.c254_aes_gcm_tag_truncation as c96
    import challenges.c1169_sig_size_speed_bench as c97
    import challenges.c503_dh_generator_validation as c98
    import challenges.c774_lamport_ots_reuse as c99
    import challenges.c1170_milestone_integrity as c100
    c95.main()
    c96.main()
    c97.main()
    c98.main()
    c99.main()
    if not (Path(__file__).resolve().parent.parent / "RESULTS.json").exists():
        import pytest
        pytest.skip("RESULTS.json not generated yet (run `run_all.py --fast --json` first)")
    c100.main()


def test_c101_to_c106_smoke():
    import challenges.c775_wots_checksum_forgery as c101
    import challenges.c1010_hpke_context_binding as c102
    import challenges.c1068_ct_memcpy_if as c103
    import challenges.c195_hmac_short_key_bruteforce as c104
    import challenges.c196_pbkdf2_salt_reuse as c105
    import challenges.c133_merkle_inclusion_proof as c106
    r101 = c101.main()
    assert r101["forged_no_csum"] == r101["trials"] and r101["forged_with_csum"] == 0
    r102 = c102.main()
    assert r102["bound_valid"] == 10 and r102["bound_replays"] == 0
    c103.main()
    r104 = c104.main()
    assert r104["recovered"] is True and r104["strong_hits"] == 0
    r105 = c105.main()
    assert r105["fixed_unique"] == 1 and r105["salted_unique"] == r105["users"]
    r106 = c106.main()
    assert r106["valid_ok"] == r106["n"] and r106["tampered_sib_ok"] == 0 and r106["wrong_leaf_ok"] == 0


def test_c107_to_c112_smoke():
    import challenges.c255_aead_key_commitment as c107
    import challenges.c1069_ct_cswap_bytes as c108
    import challenges.c504_ecdsa_rfc6979_determinism as c109
    import challenges.c890_shamir_share_refresh as c110
    import challenges.c345_rsa_pss_salt_length as c111
    import challenges.c197_hkdf_expand_limit as c112
    c107.main()
    c108.main()
    c109.main()
    c110.main()
    c111.main()
    c112.main()


def test_c113_to_c118_smoke():
    import challenges.c256_aes_gcm_zero_iv_leak as c113
    import challenges.c1070_ct_minmax_u64 as c114
    import challenges.c505_ed25519_canonical_s_check as c115
    import challenges.c346_rsa_oaep_label_binding as c116
    import challenges.c198_hmac_truncation_forgery as c117
    import challenges.c506_p256_offcurve_point_rejection as c118
    c113.main()
    c114.main()
    c115.main()
    c116.main()
    c117.main()
    c118.main()


def test_c119_to_c124_smoke():
    import challenges.c257_aes_gmac_aad_only as c119
    import challenges.c1071_ct_rotate_u64 as c120
    import challenges.c507_x448_key_agreement as c121
    import challenges.c508_ed448_sign_verify as c122
    import challenges.c258_aes_key_wrap_rfc3394 as c123
    import challenges.c259_poly1305_mac_standalone as c124
    c119.main()
    c120.main()
    c121.main()
    c122.main()
    c123.main()
    c124.main()


def test_c125_to_c130_smoke():
    import challenges.c260_aes_key_wrap_with_padding as c125
    import challenges.c1072_ct_bswap_popcount64 as c126
    import challenges.c134_blake2b_keyed_mac as c127
    import challenges.c126_shake256_xof_domain_sep as c128
    import challenges.c261_aes_ccm_aead as c129
    import challenges.c199_hkdf_expand_equivalence as c130
    c125.main()
    c126.main()
    c127.main()
    c128.main()
    c129.main()
    c130.main()


def test_c131_to_c136_smoke():
    import challenges.c262_aes_gcmsiv_nonce_misuse as c131
    import challenges.c200_scrypt_cost_scaling as c132
    import challenges.c1073_ct_clz_ctz64 as c133
    import challenges.c509_ecdsa_secp256k1_low_s as c134
    import challenges.c127_sha512_256_distinct_iv as c135
    import challenges.c510_x509_ed25519_cert_verify as c136
    r131 = c131.main()
    assert r131["distinct_cts"] == 20 and r131["tamper_bypass"] == 0
    r132 = c132.main()
    assert r132["ratio"] > 1.5
    r133 = c133.main()
    assert r133["rand_ok"] == 10000 and r133["edge_ok"] == 66
    r134 = c134.main()
    assert r134["valid_ok"] == 20 and r134["tamper_bypass"] == 0 and r134["low_s_ok"] == 20
    r135 = c135.main()
    assert r135["distinct"] == 20
    r136 = c136.main()
    assert r136["valid_ok"] == 10 and r136["tamper_bypass"] == 0


def test_c137_to_c142_smoke():
    import challenges.c263_aes_ocb3_aead as c137
    import challenges.c1286_x509_ca_chain_verify as c138
    import challenges.c1074_ct_absdiff_satsub_u64 as c139
    import challenges.c201_hkdf_sha512_ceiling as c140
    import challenges.c347_rsa_oaep_ind_cpa as c141
    import challenges.c135_hmac_sha3_256_integrity as c142
    r137 = c137.main()
    assert r137["valid_ok"] == 20 and r137["aad_bypass"] == 0 and r137["ct_bypass"] == 0
    r138 = c138.main()
    assert r138["valid_ok"] == 10 and r138["rogue_accepted"] == 0
    r139 = c139.main()
    assert r139["rand_ok"] == 10000 and r139["edge_ok"] == 36
    r140 = c140.main()
    assert r140["distinct"] == 20 and r140["max_ok"] is True and r140["over_rejected"] is True
    r141 = c141.main()
    assert r141["unique_cts"] == 20 and r141["tamper_bypass"] == 0
    r142 = c142.main()
    assert r142["valid_ok"] == 20 and r142["msg_bypass"] == 0 and r142["tag_bypass"] == 0


def test_c143_to_c148_smoke():
    import challenges.c47_aes_ecb_byte_at_a_time as c143
    import challenges.c48_aes_cbc_iv_equals_key as c144
    import challenges.c573_ecdsa_related_nonce_offset as c145
    import challenges.c397_rsa_blind_sig_forgery as c146
    import challenges.c92_rc4_second_byte_bias as c147
    import challenges.c103_truncated_lcg_crack as c148
    r143 = c143.main()
    assert r143["ecb_recovered"] == 10 and r143["cbc_ctrl_recovered"] == 0
    r144 = c144.main()
    assert r144["key_recovered"] == 20 and r144["rand_iv_ctrl"] == 0
    r145 = c145.main()
    assert r145["recovered"] == 20 and r145["csprng_ctrl"] == 0
    r146 = c146.main()
    assert r146["forged"] == 20 and r146["pss_ctrl"] == 0
    r147 = c147.main()
    assert r147["rc4_recovered"] == 5 and r147["chacha_recovered"] <= 1
    r148 = c148.main()
    assert r148["lcg_cracked"] == 10 and r148["csprng_ctrl"] == 0


def test_c149_to_c155_smoke():
    import challenges.c49_aes_ecb_cut_and_paste as c149
    import challenges.c26_aes_ctr_bitflip_privilege as c150
    import challenges.c104_repeating_key_xor_crack as c151
    import challenges.c398_rsa_leaked_d_factoring as c152
    import challenges.c105_xorshift32_state_inversion as c153
    import challenges.c399_rabin_cca_factoring as c154
    import challenges.c50_aes_ecb_random_prefix_oracle as c155
    r149 = c149.main()
    assert r149["forged"] == 20 and r149["gcm_ctrl"] == 0
    r150 = c150.main()
    assert r150["ctr_forged"] == 20 and r150["gcm_ctrl"] == 0
    r151 = c151.main()
    assert r151["xor_recovered"] == 10 and r151["chacha_ctrl"] == 0
    r152 = c152.main()
    assert r152["factored"] == 20 and r152["wrong_d_ctrl"] == 0
    r153 = c153.main()
    assert r153["cracked"] == 20 and r153["csprng_ctrl"] == 0
    r154 = c154.main()
    assert r154["factored"] == 20 and r154["padded_ctrl"] == 0
    r155 = c155.main()
    assert r155["ecb_recovered"] == 10 and r155["cbc_ctrl"] == 0


def test_c156_to_c162_smoke():
    import challenges.c51_ctr_many_time_pad_crack as c156
    import challenges.c1011_srp_zero_key_bypass as c157
    import challenges.c574_ecdsa_small_k_bruteforce as c158
    import challenges.c228_cbc_mac_iv_forgery as c159
    import challenges.c158_joux_multicollision as c160
    import challenges.c454_knapsack_lll_break as c161
    import challenges.c400_rsa_leaked_phi_factoring as c162
    r156 = c156.main()
    assert r156["reused_recovered"] == 10 and r156["unique_ctrl"] == 0
    r157 = c157.main()
    assert r157["bypassed"] == 20 and r157["validated_ctrl"] == 0
    r158 = c158.main()
    assert r158["recovered"] == 10 and r158["csprng_ctrl"] == 0
    r159 = c159.main()
    assert r159["forged"] == 20 and r159["hmac_ctrl"] == 0
    r160 = c160.main()
    assert r160["multicollisions"] == 10 and r160["sha256_ctrl"] == 0
    r161 = c161.main()
    if r161 is None or r161.get("skipped"):
        import pytest

        pytest.skip("fpylll not installed")
    assert r161["recovered"] == 10 and r161["high_density_ctrl"] == 0
    r162 = c162.main()
    assert r162["factored"] == 20 and r162["wrong_phi_ctrl"] == 0


def test_c163_to_c168_smoke():
    import challenges.c5_hill_cipher_kpa_break as c163
    import challenges.c52_mitm_double_aes as c164
    import challenges.c106_lfsr_berlekamp_massey as c165
    import challenges.c575_bsgs_dlog_32bit as c166
    import challenges.c159_crc32_linearity_forgery as c167
    import challenges.c576_ecdsa_cross_user_nonce_reuse as c168
    r163 = c163.main()
    assert r163["hill_recovered"] == 20 and r163["aes_ctrl"] == 0
    r164 = c164.main()
    assert r164["recovered"] == 10 and r164["aes128_ctrl"] == 0
    r165 = c165.main()
    assert r165["lfsr_cracked"] == 20 and r165["chacha_ctrl"] == 0
    r166 = c166.main()
    assert r166["recovered"] == 10 and r166["large_exp_ctrl"] == 0
    r167 = c167.main()
    assert r167["forged"] == 20 and r167["sha256_ctrl"] == 0
    r168 = c168.main()
    assert r168["recovered"] == 20 and r168["csprng_ctrl"] == 0


def test_c169_to_c175_smoke():
    import challenges.c6_affine_cipher_kpa_break as c169
    import challenges.c53_aes_cfb_bitflip_forgery as c170
    import challenges.c54_aes_ofb_iv_reuse as c171
    import challenges.c348_dixon_random_squares as c172
    import challenges.c925_shamir_additive_malleability as c173
    import challenges.c577_elgamal_small_order_gen as c174
    import challenges.c55_feistel_2round_kpa_break as c175
    r169 = c169.main()
    assert r169["affine_recovered"] == 20 and r169["aes_ctrl"] == 0
    r170 = c170.main()
    assert r170["cfb_forged"] == 20 and r170["gcm_ctrl"] == 0
    r171 = c171.main()
    assert r171["reused_recovered"] == 20 and r171["unique_ctrl"] == 0
    r172 = c172.main()
    assert r172["factored"] == 10 and r172["prime_ctrl"] == 0
    r173 = c173.main()
    assert r173["shifted_ok"] == 20 and r173["vss_bypass"] == 0
    r174 = c174.main()
    assert r174["recovered"] == 20 and r174["full_order_ctrl"] == 0
    r175 = c175.main()
    assert r175["recovered"] == 20 and r175["aes_ctrl"] == 0


def test_c176_to_c181_smoke():
    import challenges.c349_rsa_common_prime_multi_target as c176
    import challenges.c56_aes_cbc_chosen_iv_distinguisher as c177
    import challenges.c1_caesar_chi_squared_break as c178
    import challenges.c511_ecdsa_zero_sig_bypass as c179
    import challenges.c350_rsa_degenerate_e1 as c180
    import challenges.c93_otp_crib_drag_recovery as c181
    r176 = c176.main()
    assert r176["vuln_factored"] == 10 and r176["ctrl_factored"] == 0
    r177 = c177.main()
    assert r177["distinguished"] == 20 and r177["rand_iv_ctrl"] == 0
    r178 = c178.main()
    assert r178["recovered"] == 20 and r178["chacha_ctrl"] == 0
    r179 = c179.main()
    assert r179["buggy_forged"] == 20 and r179["strict_ctrl"] == 0
    r180 = c180.main()
    assert r180["e1_forged"] == 20 and r180["pss_ctrl"] == 0
    r181 = c181.main()
    assert r181["reused_recovered"] == 20 and r181["true_otp_ctrl"] == 0


def test_c182_to_c187_smoke():
    import challenges.c401_pollard_pm1_factoring as c182
    import challenges.c402_pollard_rho_dlog as c183
    import challenges.c403_rsa_small_m_cuberoot as c184
    import challenges.c1012_dh_unauthenticated_mitm as c185
    import challenges.c136_cbcmac_length_extension as c186
    import challenges.c7_vigenere_ic_break as c187
    r182 = c182.main()
    assert r182["factored"] == 10 and r182["safe_ctrl"] == 0
    r183 = c183.main()
    assert r183["recovered"] == 10 and r183["large_ctrl"] == 0
    r184 = c184.main()
    assert r184["recovered"] == 20 and r184["oaep_ctrl"] == 0
    r185 = c185.main()
    assert r185["mitm_intercepted"] == 20 and r185["auth_ctrl"] == 0
    r186 = c186.main()
    assert r186["forged"] == 20 and r186["hmac_ctrl"] == 0
    r187 = c187.main()
    assert r187["recovered"] == 20 and r187["chacha_ctrl"] == 0


def test_c188_to_c192_smoke():
    import challenges.c404_rsa_crt_dp_dq_mismatch as c188
    import challenges.c27_ecb_block_reordering as c189
    import challenges.c578_dsa_nonce_reuse_recovery as c190
    import challenges.c202_hmac_equivalent_keys as c191
    import challenges.c8_columnar_transposition_break as c192
    r188 = c188.main()
    assert r188["factored"] == 20 and r188["guarded_ctrl"] == 0
    r189 = c189.main()
    assert r189["ecb_forged"] == 20 and r189["gcm_ctrl"] == 0
    r190 = c190.main()
    assert r190["recovered"] == 20 and r190["distinct_ctrl"] == 0
    r191 = c191.main()
    assert r191["equiv_collided"] == 20 and r191["fixed32_ctrl"] == 0
    r192 = c192.main()
    assert r192["recovered"] == 20 and r192["chacha_ctrl"] == 0


def test_c193_to_c198_smoke():
    import challenges.c405_rsa_small_crt_dp as c193
    import challenges.c28_cbc_tail_truncation_forgery as c194
    import challenges.c579_ecdsa_partial_nonce_search as c195
    import challenges.c926_paillier_reused_r_leak as c196
    import challenges.c9_rail_fence_cipher_break as c197
    import challenges.c29_xtea_reduced_round_diff as c198
    r193 = c193.main()
    assert r193["factored"] == 10 and r193["full_dp_ctrl"] == 0
    r194 = c194.main()
    assert r194["cbc_forged"] == 20 and r194["gcm_ctrl"] == 0
    r195 = c195.main()
    assert r195["recovered"] == 10 and r195["csprng_ctrl"] == 0
    r196 = c196.main()
    assert r196["recovered"] == 20 and r196["fresh_r_ctrl"] == 0
    r197 = c197.main()
    assert r197["recovered"] == 20 and r197["chacha_ctrl"] == 0
    r198 = c198.main()
    assert r198["distinguished"] == 20 and r198["full64_ctrl"] == 0


def test_c199_to_c200_smoke():
    import challenges.c580_schnorr_nonce_reuse_recovery as c199
    import challenges.c1171_bicentennial_milestone_gate as c200
    r199 = c199.main()
    assert r199["recovered"] == 20 and r199["distinct_ctrl"] == 0
    if not (Path(__file__).resolve().parent.parent / "RESULTS.json").exists():
        import pytest
        pytest.skip("RESULTS.json not generated yet (run `run_all.py --fast --json` first)")
    r200 = c200.main()
    assert r200["files"] >= 200 and r200["fails"] == 0


def test_c201_to_c205_smoke():
    import challenges.c264_aes_gcm_siv_vs_gcm_nonce_reuse as c201
    import challenges.c406_rsa_pkcs1v15_bleichenbacher_06_cube as c202
    import challenges.c581_ecdsa_sighash_single_bug as c203
    import challenges.c137_md_chosen_prefix_collision as c204
    import challenges.c10_substitution_cipher_bigram_break as c205
    r201 = c201.main()
    assert r201["gcm_recovered"] == 20 and r201["gcmsiv_ctrl"] == 0
    r202 = c202.main()
    assert r202["naive_forged"] == 20 and r202["strict_ctrl"] == 0
    r203 = c203.main()
    assert r203["replayed"] == 20 and r203["bound_ctrl"] == 0
    r204 = c204.main()
    assert r204["collided"] == 10 and r204["sha256_ctrl"] == 0
    r205 = c205.main()
    assert r205["recovered"] == 5 and r205["chacha_ctrl"] == 0


def test_c206_to_c211_smoke():
    import challenges.c455_rsa_small_e_coppersmith_pad as c206
    import challenges.c265_chacha20_poly1305_poly_key_reuse as c207
    import challenges.c229_jwt_alg_none_bypass as c208
    import challenges.c512_ecdh_twist_security_leak as c209
    import challenges.c57_des_weak_key_involution as c210
    import challenges.c203_pbkdf2_hmac_key_wrap_equiv as c211
    r206 = c206.main()
    assert r206["recovered"] == 20 and r206["oaep_ctrl"] == 0
    r207 = c207.main()
    assert r207["forged"] == 20 and r207["unique_ctrl"] == 0
    r208 = c208.main()
    assert r208["bypassed"] == 20 and r208["strict_ctrl"] == 0
    r209 = c209.main()
    assert r209["recovered"] == 10 and r209["validated_ctrl"] == 0
    r210 = c210.main()
    assert r210["involutions"] == 20 and r210["aes_ctrl"] == 0
    r211 = c211.main()
    assert r211["collided"] == 20 and r211["distinct_ctrl"] == 0


def test_c212_to_c218_smoke():
    import challenges.c407_rsa_malleable_unpadded_multiply as c212
    import challenges.c303_aes_gcm_short_nonce_collision as c213
    import challenges.c582_ecdsa_pubkey_recovery_ambiguity as c214
    import challenges.c927_elgamal_ciphertext_malleability as c215
    import challenges.c138_sha256_xor_mac_forgery as c216
    import challenges.c107_rc4_weak_iv_fms_bias as c217
    import challenges.c11_playfair_digraph_symmetry_break as c218
    r212 = c212.main()
    assert r212["recovered"] == 20 and r212["oaep_ctrl"] == 0
    r213 = c213.main()
    assert r213["collided"] == 10 and r213["nonce96_ctrl"] == 0
    r214 = c214.main()
    assert r214["ambiguous"] == 20 and r214["bound_v_ctrl"] == 0
    r215 = c215.main()
    assert r215["malleated"] == 20 and r215["gcm_ctrl"] == 0
    r216 = c216.main()
    assert r216["forged"] == 20 and r216["hmac_ctrl"] == 0
    r217 = c217.main()
    assert r217["rc4_recovered"] == 5 and r217["chacha_ctrl"] <= 1
    r218 = c218.main()
    assert r218["distinguished"] == 20 and r218["aes_ctrl"] == 0


def test_c219_to_c225_smoke():
    import challenges.c351_rsa_multi_prime_shared_factor as c219
    import challenges.c58_aes_cbc_iv_first_block_forge as c220
    import challenges.c513_ed25519_small_order_pubkey_bypass as c221
    import challenges.c583_dh_composite_modulus_crt as c222
    import challenges.c204_hmac_prefix_oracle_forgery as c223
    import challenges.c30_feistel_slide_attack_distinguisher as c224
    import challenges.c266_aes_ctr_counter_wrap_reuse as c225
    r219 = c219.main()
    assert r219["shared_factored"] == 10 and r219["indep_ctrl"] == 0
    r220 = c220.main()
    assert r220["cbc_forged"] == 20 and r220["gcm_ctrl"] == 0
    r221 = c221.main()
    assert r221["naive_forged"] == 20 and r221["strict_ctrl"] == 0
    r222 = c222.main()
    assert r222["recovered"] == 10 and r222["safe_ctrl"] == 0
    r223 = c223.main()
    assert r223["forged"] == 20 and r223["ct_ctrl"] == 0
    r224 = c224.main()
    assert r224["slid_hits"] == 20 and r224["distinct_ctrl"] == 0
    r225 = c225.main()
    assert r225["wrapped_recovered"] == 10 and r225["ctr128_ctrl"] == 0


def test_c226_to_c232_smoke():
    import challenges.c408_rsa_fermat_imbalanced_shift as c226
    import challenges.c267_aes_gcm_zero_ghash_key_forgery as c227
    import challenges.c514_ecdsa_hash_truncation_confusion as c228
    import challenges.c891_shamir_threshold_boundary as c229
    import challenges.c31_speck_reduced_round_diff as c230
    import challenges.c160_crc16_linearity_patch as c231
    import challenges.c2_atbash_involution_break as c232
    r226 = c226.main()
    assert r226["factored"] == 10 and r226["random_ctrl"] == 0
    r227 = c227.main()
    assert r227["forged"] == 20 and r227["gcm_ctrl"] == 0
    r228 = c228.main()
    assert r228["forged"] == 20 and r228["sha256_ctrl"] == 0
    r229 = c229.main()
    assert r229["t_recovered"] == 20 and r229["tm1_ctrl"] == 0
    r230 = c230.main()
    assert r230["distinguished"] == 20 and r230["full22_ctrl"] == 0
    r231 = c231.main()
    assert r231["forged"] == 20 and r231["sha256_ctrl"] == 0
    r232 = c232.main()
    assert r232["recovered"] == 20 and r232["chacha_ctrl"] == 0


def test_c233_to_c239_smoke():
    import challenges.c352_rsa_reused_prime_different_e as c233
    import challenges.c32_aes_cbc_iv_reuse_prefix_leak as c234
    import challenges.c584_ecdsa_cross_domain_k_reuse as c235
    import challenges.c205_hkdf_salt_zero_vs_empty as c236
    import challenges.c59_tea_equivalent_keys_property as c237
    import challenges.c3_rot13_self_inverse_break as c238
    import challenges.c161_merkle_tree_odd_leaf_duplication as c239
    r233 = c233.main()
    assert r233["recovered"] == 20 and r233["indep_ctrl"] == 0
    r234 = c234.main()
    assert r234["distinguished"] == 20 and r234["rand_iv_ctrl"] == 0
    r235 = c235.main()
    assert r235["recovered"] == 20 and r235["domain_sep_ctrl"] == 0
    r236 = c236.main()
    assert r236["equiv_collided"] == 20 and r236["rand_salt_ctrl"] == 0
    r237 = c237.main()
    assert r237["collided"] == 20 and r237["aes_ctrl"] == 0
    r238 = c238.main()
    assert r238["recovered"] == 20 and r238["chacha_ctrl"] == 0
    r239 = c239.main()
    assert r239["collided"] == 20 and r239["safe_ctrl"] == 0


def test_c240_to_c246_smoke():
    import challenges.c409_rsa_wiener_small_d_512 as c240
    import challenges.c33_aes_ecb_known_block_dictionary as c241
    import challenges.c515_ecdsa_low_r_grinding_distinguisher as c242
    import challenges.c94_chacha20_counter_overlap_reuse as c243
    import challenges.c206_pbkdf2_iter1_pin_crack as c244
    import challenges.c4_polybius_square_break as c245
    import challenges.c139_sha256_concat_field_confusion as c246
    r240 = c240.main()
    assert r240["recovered"] == 20 and r240["std_ctrl"] == 0
    r241 = c241.main()
    assert r241["decoded"] == 20 and r241["gcm_ctrl"] == 0
    r242 = c242.main()
    assert r242["distinguished"] == 20 and r242["uniform_ctrl"] == 0
    r243 = c243.main()
    assert r243["recovered"] == 20 and r243["distinct_ctrl"] == 0
    r244 = c244.main()
    assert r244["cracked"] == 20 and r244["high_entropy_ctrl"] == 0
    r245 = c245.main()
    assert r245["recovered"] == 20 and r245["chacha_ctrl"] == 0
    r246 = c246.main()
    assert r246["collided"] == 20 and r246["prefixed_ctrl"] == 0
