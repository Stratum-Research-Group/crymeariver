#!/usr/bin/env python3
"""Run all proper challenges and write RESULTS.md from their observed output."""

import shutil
import subprocess
import sys
from pathlib import Path

CHALLENGES = [
    ("python3", "challenges/c1_c2a_verify.py"),
    ("python3", "challenges/c2b_factoring_ladder.py"),
    ("python3", "challenges/c3_batch_gcd.py"),
    ("python3", "challenges/c4_wiener_sweep.py"),
    ("python3", "challenges/c5_hnp_fpylll_grid.py"),
    ("python3", "challenges/c6_ecdsa_nonce_reuse.py"),
    ("sage", "challenges/c7_coppersmith.sage"),
    ("python3", "challenges/c8_hastad_broadcast.py"),
    ("python3", "challenges/c9_crt_fault.py"),
    ("python3", "challenges/c10_bleichenbacher.py"),
    ("python3", "challenges/c11_ascad_pca.py"),
    ("python3", "challenges/c12_shor_and_resources.py"),
    ("python3", "challenges/c13_pqc_acvp.py"),
    ("python3", "challenges/c14_common_modulus.py"),
    ("python3", "challenges/c15_pohlig_hellman.py"),
    ("python3", "challenges/c16_invalid_curve_ecdh.py"),
    ("python3", "challenges/c17_aes_gcm_nonce_reuse.py"),
    ("python3", "challenges/c18_cbc_padding_oracle.py"),
    ("python3", "challenges/c19_fermat_close_primes.py"),
    ("python3", "challenges/c20_franklin_reiter.py"),
    ("python3", "challenges/c21_mt19937_clone.py"),
    ("python3", "challenges/c22_hash_length_extension.py"),
    ("python3", "challenges/c23_e3_sig_forgery.py"),
    ("python3", "challenges/c24_lwe_bkz_ladder.py"),
    ("python3", "challenges/c25_sha1_space_probes.py"),
    ("sage", "challenges/c26_boneh_durfee.sage"),
    ("python3", "challenges/c27_kocher_timing.py"),
    ("python3", "challenges/c28_ecdsa_lcg_nonces.py"),
    ("python3", "challenges/c29_cayley_tensor_qubit.py"),
    ("python3", "challenges/c30_babai_cvp.py"),
    ("python3", "challenges/c31_lwe_babai_cvp.py"),
    ("python3", "challenges/c32_bleichenbacher_fft_ecdsa.py"),
    ("sage", "challenges/c33_coppersmith_stereotyped.sage"),
    ("python3", "challenges/c34_rsa_lsb_oracle.py"),
    ("python3", "challenges/c35_cbc_bitflip.py"),
    ("python3", "challenges/c36_ecdsa_malleability.py"),
    ("python3", "challenges/c37_hastad_e5.py"),
    ("python3", "challenges/c38_dh_small_subgroup.py"),
    ("python3", "challenges/c39_aes_ctr_nonce_reuse.py"),
    ("python3", "challenges/c40_weak_kdf_vs_pbkdf2.py"),
    ("python3", "challenges/c41_weak_prng_rsa.py"),
    ("python3", "challenges/c42_aes_ecb_distinguisher.py"),
    ("python3", "challenges/c43_hmac_timing.py"),
    ("python3", "challenges/c44_shamir_feldman_vss.py"),
    ("python3", "challenges/c45_chacha20_poly1305_nonce_reuse.py"),
    ("python3", "challenges/c46_rsa_blinding.py"),
    ("python3", "challenges/c47_schnorr_rogue_key.py"),
    ("python3", "challenges/c48_x25519_small_order.py"),
    ("python3", "challenges/c49_merkle_second_preimage.py"),
    ("python3", "challenges/c50_jwt_key_confusion.py"),
    ("python3", "challenges/c51_dh_mitm_vs_signed_ecdhe.py"),
    ("python3", "challenges/c52_hkdf_domain_separation.py"),
    ("python3", "challenges/c53_crt_fault_native_guard.py"),
    ("python3", "challenges/c54_aes_gcm_non96_iv.py"),
    ("python3", "challenges/c55_textbook_rsa_homomorphism.py"),
    ("python3", "challenges/c56_shamir_biased_coeff.py"),
    ("python3", "challenges/c57_rsa_pss_vs_pkcs1v15.py"),
    ("python3", "challenges/c58_chacha20_nonce_reuse.py"),
    ("python3", "challenges/c59_ct_sbox_lookup.py"),
    ("python3", "challenges/c60_ed25519_context_sep.py"),
    ("python3", "challenges/c61_ct_memcmp.py"),
    ("python3", "challenges/c62_manger_oracle.py"),
    ("python3", "challenges/c63_x25519_clamping.py"),
    ("python3", "challenges/c64_hybrid_x25519_mlkem.py"),
    ("python3", "challenges/c65_ct_select_u64.py"),
    ("python3", "challenges/c66_siv_nonce_misuse_resistant.py"),
    ("python3", "challenges/c67_hybrid_ed25519_mldsa.py"),
    ("python3", "challenges/c68_wiener_vs_bd_boundary.py"),
    ("python3", "challenges/c69_pollard_rho_dlog.py"),
    ("python3", "challenges/c70_birthday_collision.py"),
    ("python3", "challenges/c71_cbcmac_forgery.py"),
    ("python3", "challenges/c72_rsa_leaked_dp.py"),
    ("python3", "challenges/c73_pollard_p_minus_1.py"),
    ("python3", "challenges/c74_williams_p_plus_1.py"),
    ("python3", "challenges/c75_lenstra_ecm.py"),
    ("python3", "challenges/c76_ct_cswap_u64.py"),
    ("python3", "challenges/c77_suite_pca_telemetry.py"),
    ("python3", "challenges/c78_hastad_linear_scale.py"),
    ("python3", "challenges/c79_aes_gcm_multiblock_aad.py"),
    ("python3", "challenges/c80_ct_add_sub_mod64.py"),
    ("python3", "challenges/c81_ct_mul_inv_mod64.py"),
    ("python3", "challenges/c82_rsa_cross_mode_confusion.py"),
    ("python3", "challenges/c83_elgamal_malleability_reuse.py"),
    ("python3", "challenges/c84_sha3_sponge_immunity.py"),
    ("python3", "challenges/c85_paillier_malleability.py"),
    ("python3", "challenges/c86_crt_fault_vs_native.py"),
    ("python3", "challenges/c87_scrypt_vs_sha256.py"),
    ("python3", "challenges/c88_ct_eq_lt_u64.py"),
    ("python3", "challenges/c89_ct_zero_nonzero.py"),
    ("python3", "challenges/c90_rsa_e3_low_msg.py"),
    ("python3", "challenges/c91_forward_secrecy_ecdhe.py"),
    ("python3", "challenges/c92_chacha20_aad_tag_integrity.py"),
    ("python3", "challenges/c93_ed25519_batch_verify.py"),
    ("python3", "challenges/c94_hkdf_entropy_extract.py"),
    ("python3", "challenges/c95_ct_memzero.py"),
    ("python3", "challenges/c96_aes_gcm_tag_truncation.py"),
    ("python3", "challenges/c97_sig_size_speed_bench.py"),
    ("python3", "challenges/c98_dh_generator_validation.py"),
    ("python3", "challenges/c99_lamport_ots_reuse.py"),
    ("python3", "challenges/c100_milestone_integrity.py"),
    ("python3", "challenges/c101_wots_checksum_forgery.py"),
    ("python3", "challenges/c102_hpke_context_binding.py"),
    ("python3", "challenges/c103_ct_memcpy_if.py"),
    ("python3", "challenges/c104_hmac_short_key_bruteforce.py"),
    ("python3", "challenges/c105_pbkdf2_salt_reuse.py"),
    ("python3", "challenges/c106_merkle_inclusion_proof.py"),
    ("python3", "challenges/c107_aead_key_commitment.py"),
    ("python3", "challenges/c108_ct_cswap_bytes.py"),
    ("python3", "challenges/c109_ecdsa_rfc6979_determinism.py"),
    ("python3", "challenges/c110_shamir_share_refresh.py"),
    ("python3", "challenges/c111_rsa_pss_salt_length.py"),
    ("python3", "challenges/c112_hkdf_expand_limit.py"),
    ("python3", "challenges/c113_aes_gcm_zero_iv_leak.py"),
    ("python3", "challenges/c114_ct_minmax_u64.py"),
    ("python3", "challenges/c115_ed25519_canonical_s_check.py"),
    ("python3", "challenges/c116_rsa_oaep_label_binding.py"),
    ("python3", "challenges/c117_hmac_truncation_forgery.py"),
    ("python3", "challenges/c118_p256_offcurve_point_rejection.py"),
    ("python3", "challenges/c119_aes_gmac_aad_only.py"),
    ("python3", "challenges/c120_ct_rotate_u64.py"),
    ("python3", "challenges/c121_x448_key_agreement.py"),
    ("python3", "challenges/c122_ed448_sign_verify.py"),
    ("python3", "challenges/c123_aes_key_wrap_rfc3394.py"),
    ("python3", "challenges/c124_poly1305_mac_standalone.py"),
    ("python3", "challenges/c125_aes_key_wrap_with_padding.py"),
    ("python3", "challenges/c126_ct_bswap_popcount64.py"),
    ("python3", "challenges/c127_blake2b_keyed_mac.py"),
    ("python3", "challenges/c128_shake256_xof_domain_sep.py"),
    ("python3", "challenges/c129_aes_ccm_aead.py"),
    ("python3", "challenges/c130_hkdf_expand_equivalence.py"),
    ("python3", "challenges/c131_aes_gcmsiv_nonce_misuse.py"),
    ("python3", "challenges/c132_scrypt_cost_scaling.py"),
    ("python3", "challenges/c133_ct_clz_ctz64.py"),
    ("python3", "challenges/c134_ecdsa_secp256k1_low_s.py"),
    ("python3", "challenges/c135_sha512_256_distinct_iv.py"),
    ("python3", "challenges/c136_x509_ed25519_cert_verify.py"),
    ("python3", "challenges/c137_aes_ocb3_aead.py"),
    ("python3", "challenges/c138_x509_ca_chain_verify.py"),
    ("python3", "challenges/c139_ct_absdiff_satsub_u64.py"),
    ("python3", "challenges/c140_hkdf_sha512_ceiling.py"),
    ("python3", "challenges/c141_rsa_oaep_ind_cpa.py"),
    ("python3", "challenges/c142_hmac_sha3_256_integrity.py"),
    ("python3", "challenges/c143_aes_ecb_byte_at_a_time.py"),
    ("python3", "challenges/c144_aes_cbc_iv_equals_key.py"),
    ("python3", "challenges/c145_ecdsa_related_nonce_offset.py"),
    ("python3", "challenges/c146_rsa_blind_sig_forgery.py"),
    ("python3", "challenges/c147_rc4_second_byte_bias.py"),
    ("python3", "challenges/c148_truncated_lcg_crack.py"),
    ("python3", "challenges/c149_aes_ecb_cut_and_paste.py"),
    ("python3", "challenges/c150_aes_ctr_bitflip_privilege.py"),
    ("python3", "challenges/c151_repeating_key_xor_crack.py"),
    ("python3", "challenges/c152_rsa_leaked_d_factoring.py"),
    ("python3", "challenges/c153_xorshift32_state_inversion.py"),
    ("python3", "challenges/c154_rabin_cca_factoring.py"),
    ("python3", "challenges/c155_aes_ecb_random_prefix_oracle.py"),
    ("python3", "challenges/c156_ctr_many_time_pad_crack.py"),
    ("python3", "challenges/c157_srp_zero_key_bypass.py"),
    ("python3", "challenges/c158_ecdsa_small_k_bruteforce.py"),
    ("python3", "challenges/c159_cbc_mac_iv_forgery.py"),
    ("python3", "challenges/c160_joux_multicollision.py"),
    ("python3", "challenges/c161_knapsack_lll_break.py"),
    ("python3", "challenges/c162_rsa_leaked_phi_factoring.py"),
    ("python3", "challenges/c163_hill_cipher_kpa_break.py"),
    ("python3", "challenges/c164_mitm_double_aes.py"),
    ("python3", "challenges/c165_lfsr_berlekamp_massey.py"),
    ("python3", "challenges/c166_bsgs_dlog_32bit.py"),
    ("python3", "challenges/c167_crc32_linearity_forgery.py"),
    ("python3", "challenges/c168_ecdsa_cross_user_nonce_reuse.py"),
    ("python3", "challenges/c169_affine_cipher_kpa_break.py"),
    ("python3", "challenges/c170_aes_cfb_bitflip_forgery.py"),
    ("python3", "challenges/c171_aes_ofb_iv_reuse.py"),
    ("python3", "challenges/c172_dixon_random_squares.py"),
    ("python3", "challenges/c173_shamir_additive_malleability.py"),
    ("python3", "challenges/c174_elgamal_small_order_gen.py"),
    ("python3", "challenges/c175_feistel_2round_kpa_break.py"),
    ("python3", "challenges/c176_rsa_common_prime_multi_target.py"),
    ("python3", "challenges/c177_aes_cbc_chosen_iv_distinguisher.py"),
    ("python3", "challenges/c178_caesar_chi_squared_break.py"),
    ("python3", "challenges/c179_ecdsa_zero_sig_bypass.py"),
    ("python3", "challenges/c180_rsa_degenerate_e1.py"),
    ("python3", "challenges/c181_otp_crib_drag_recovery.py"),
    ("python3", "challenges/c182_pollard_pm1_factoring.py"),
    ("python3", "challenges/c183_pollard_rho_dlog.py"),
    ("python3", "challenges/c184_rsa_small_m_cuberoot.py"),
    ("python3", "challenges/c185_dh_unauthenticated_mitm.py"),
    ("python3", "challenges/c186_cbcmac_length_extension.py"),
    ("python3", "challenges/c187_vigenere_ic_break.py"),
    ("python3", "challenges/c188_rsa_crt_dp_dq_mismatch.py"),
    ("python3", "challenges/c189_ecb_block_reordering.py"),
    ("python3", "challenges/c190_dsa_nonce_reuse_recovery.py"),
    ("python3", "challenges/c191_hmac_equivalent_keys.py"),
    ("python3", "challenges/c192_columnar_transposition_break.py"),
    ("python3", "challenges/c193_rsa_small_crt_dp.py"),
    ("python3", "challenges/c194_cbc_tail_truncation_forgery.py"),
    ("python3", "challenges/c195_ecdsa_partial_nonce_search.py"),
    ("python3", "challenges/c196_paillier_reused_r_leak.py"),
    ("python3", "challenges/c197_rail_fence_cipher_break.py"),
    ("python3", "challenges/c198_xtea_reduced_round_diff.py"),
    ("python3", "challenges/c199_schnorr_nonce_reuse_recovery.py"),
    ("python3", "challenges/c200_bicentennial_milestone_gate.py"),
    ("python3", "challenges/c201_aes_gcm_siv_vs_gcm_nonce_reuse.py"),
    ("python3", "challenges/c202_rsa_pkcs1v15_bleichenbacher_06_cube.py"),
    ("python3", "challenges/c203_ecdsa_sighash_single_bug.py"),
    ("python3", "challenges/c204_md_chosen_prefix_collision.py"),
    ("python3", "challenges/c205_substitution_cipher_bigram_break.py"),
    ("python3", "challenges/c206_rsa_small_e_coppersmith_pad.py"),
    ("python3", "challenges/c207_chacha20_poly1305_poly_key_reuse.py"),
    ("python3", "challenges/c208_jwt_alg_none_bypass.py"),
    ("python3", "challenges/c209_ecdh_twist_security_leak.py"),
    ("python3", "challenges/c210_des_weak_key_involution.py"),
    ("python3", "challenges/c211_pbkdf2_hmac_key_wrap_equiv.py"),
    ("python3", "challenges/c212_rsa_malleable_unpadded_multiply.py"),
    ("python3", "challenges/c213_aes_gcm_short_nonce_collision.py"),
    ("python3", "challenges/c214_ecdsa_pubkey_recovery_ambiguity.py"),
    ("python3", "challenges/c215_elgamal_ciphertext_malleability.py"),
    ("python3", "challenges/c216_sha256_xor_mac_forgery.py"),
    ("python3", "challenges/c217_rc4_weak_iv_fms_bias.py"),
    ("python3", "challenges/c218_playfair_digraph_symmetry_break.py"),
    ("python3", "challenges/c219_rsa_multi_prime_shared_factor.py"),
    ("python3", "challenges/c220_aes_cbc_iv_first_block_forge.py"),
    ("python3", "challenges/c221_ed25519_small_order_pubkey_bypass.py"),
    ("python3", "challenges/c222_dh_composite_modulus_crt.py"),
    ("python3", "challenges/c223_hmac_prefix_oracle_forgery.py"),
    ("python3", "challenges/c224_feistel_slide_attack_distinguisher.py"),
    ("python3", "challenges/c225_aes_ctr_counter_wrap_reuse.py"),
    ("python3", "challenges/c226_rsa_fermat_imbalanced_shift.py"),
    ("python3", "challenges/c227_aes_gcm_zero_ghash_key_forgery.py"),
    ("python3", "challenges/c228_ecdsa_hash_truncation_confusion.py"),
    ("python3", "challenges/c229_shamir_threshold_boundary.py"),
    ("python3", "challenges/c230_speck_reduced_round_diff.py"),
    ("python3", "challenges/c231_crc16_linearity_patch.py"),
    ("python3", "challenges/c232_atbash_involution_break.py"),
    ("python3", "challenges/c233_rsa_reused_prime_different_e.py"),
    ("python3", "challenges/c234_aes_cbc_iv_reuse_prefix_leak.py"),
    ("python3", "challenges/c235_ecdsa_cross_domain_k_reuse.py"),
    ("python3", "challenges/c236_hkdf_salt_zero_vs_empty.py"),
    ("python3", "challenges/c237_tea_equivalent_keys_property.py"),
    ("python3", "challenges/c238_rot13_self_inverse_break.py"),
    ("python3", "challenges/c239_merkle_tree_odd_leaf_duplication.py"),
    ("python3", "challenges/c240_rsa_wiener_small_d_512.py"),
    ("python3", "challenges/c241_aes_ecb_known_block_dictionary.py"),
    ("python3", "challenges/c242_ecdsa_low_r_grinding_distinguisher.py"),
    ("python3", "challenges/c243_chacha20_counter_overlap_reuse.py"),
    ("python3", "challenges/c244_pbkdf2_iter1_pin_crack.py"),
    ("python3", "challenges/c245_polybius_square_break.py"),
    ("python3", "challenges/c246_sha256_concat_field_confusion.py"),
]


def main():
    fast = "--fast" in sys.argv
    strict = "--strict" in sys.argv
    rows = []
    failed = False
    skipped_any = False
    from concurrent.futures import ThreadPoolExecutor
    from datetime import datetime, timezone

    def run_one(item):
        runner, script = item
        if fast and any(k in script for k in ("c7_", "c3_")):
            return [(script, f"[SKIP] {script}: skipped in --fast mode")], False, True
        if runner == "sage" and shutil.which("sage") is None:
            line = f"[SKIP] {script}: sage not installed"
            return [(script, line)], False, True
        cmd = [sys.executable if runner == "python3" else runner, script]
        if fast and any(k in script for k in ("c5_", "c10_", "c24_")):
            cmd.append("--fast")
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
            out_rows = []
            had_skip = False
            for line in proc.stdout.strip().splitlines():
                if "skipped" in line.lower():
                    tag = "SKIP"
                    had_skip = True
                else:
                    tag = "OK"
                out_rows.append((script, f"[{tag}] {line}"))
            return out_rows, False, had_skip
        except subprocess.CalledProcessError as exc:
            err = (exc.stderr or exc.stdout or str(exc)).strip().splitlines()[-1:] or ["error"]
            return [(script, f"[FAIL] {err[0]}")], True, False

    with ThreadPoolExecutor(max_workers=4) as pool:
        for out_rows, is_fail, is_skip in pool.map(run_one, CHALLENGES):
            if is_fail:
                failed = True
            if is_skip:
                skipped_any = True
            for script, line in out_rows:
                rows.append((script, line))
                print(line)

    try:
        commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    md = [
        "# Proper Challenges Results",
        "",
        f"Generated automatically by `challenges/run_all.py` at `{commit}` ({stamp}).",
        "",
        "| Script | Observed Output |",
        "| :--- | :--- |",
    ]
    for script, line in rows:
        md.append(f"| `{script}` | `{line}` |")

    Path("RESULTS.md").write_text("\n".join(md) + "\n")
    print("\nWrote RESULTS.md")
    if "--summary" in sys.argv:
        counts = {"PASS": 0, "OK": 0, "SKIP": 0, "FAIL": 0}
        for _, line in rows:
            for k in counts:
                if line.startswith(f"[{k}]"):
                    counts[k] += 1
                    break
        print(f"Summary: PASS={counts['PASS']} OK={counts['OK']} SKIP={counts['SKIP']} FAIL={counts['FAIL']} (total={len(rows)})")
    if "--json" in sys.argv:
        import json
        json_rows = [{"script": s, "output": o} for s, o in rows]
        Path("RESULTS.json").write_text(json.dumps(json_rows, indent=2) + "\n")
        print("Wrote RESULTS.json")
    if failed or (strict and skipped_any):
        sys.exit(1)


if __name__ == "__main__":
    main()
