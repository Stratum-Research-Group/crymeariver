# Chapter 1 · `RET` — Retained out-of-book items (web, platform, identity, supply chain, TEE, microarch, AI)

**Companion** · chapter 1 of 1 · block `RET` · `C1181`–`C1370` · 190 items

Domain as the registry defines it: Retained out-of-book items (web, platform, identity, supply chain, TEE, microarch, AI).

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/WEB3_SUPPLY_CHAIN_AND_AI_PRIVACY.md](../../../../docs/WEB3_SUPPLY_CHAIN_AND_AI_PRIVACY.md) · [docs/CVE_INDEX.md](../../../../docs/CVE_INDEX.md)

Tiers present: easy 105 · medium 75 · hard 8 · advanced 1 · extra 1

Tiers absent: none

Kind: attack 33 · model 157

## easy (105)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1181` | X.509 Null-Byte CommonName Spoofing (`bank.com\x00.evil.com`) | model | [c1181_x509_null_byte_cn_spoofing_moxie.py](../../../../challenges/c1181_x509_null_byte_cn_spoofing_moxie.py) |
| `C1182` | Ethereum `ecrecover` Returning `0x0` Address Bypass | model | [c1182_ethereum_ecrecover_zero_address_bypass.py](../../../../challenges/c1182_ethereum_ecrecover_zero_address_bypass.py) |
| `C1183` | ERC-2612 `permit()` Missing Nonce Increment Replay | model | [c1183_erc2612_permit_missing_nonce_replay.py](../../../../challenges/c1183_erc2612_permit_missing_nonce_replay.py) |
| `C1184` | ACME HTTP-01 Single-Vantage BGP Hijack vs. Multi-Perspective Validation | model | [c1184_acme_http01_domain_validation_hijack.py](../../../../challenges/c1184_acme_http01_domain_validation_hijack.py) |
| `C1185` | DNSSEC NSEC3 Offline Dictionary Zone Walking vs. NSEC5 | model | [c1185_dnssec_nsec3_zone_walking_offline_crack.py](../../../../challenges/c1185_dnssec_nsec3_zone_walking_offline_crack.py) |
| `C1186` | OCSP Soft-Fail Revocation Bypass vs. TLS Must-Staple | model | [c1186_ocsp_stapling_must_staple_soft_fail.py](../../../../challenges/c1186_ocsp_stapling_must_staple_soft_fail.py) |
| `C1187` | TPM 2.0 PCR Extend Non-Commutativity & Boot-Order Binding | model | [c1187_tpm2_pcr_extend_order_sensitivity.py](../../../../challenges/c1187_tpm2_pcr_extend_order_sensitivity.py) |
| `C1188` | FIDO2 / WebAuthn Monotonic `signCount` Clone Detection | model | [c1188_fido2_signcount_cloned_authenticator_detect.py](../../../../challenges/c1188_fido2_signcount_cloned_authenticator_detect.py) |
| `C1189` | C1189 [MODEL]: AI Agent / MCP Tool-Call Token & Attestation Replay. | model | [c1189_mcp_agent_token_replay.py](../../../../challenges/c1189_mcp_agent_token_replay.py) |
| `C1190` | C1190 [MODEL]: C2PA Content-Credentials Manifest Stripping & Hard-Binding Check. | model | [c1190_c2pa_provenance_manifest_strip.py](../../../../challenges/c1190_c2pa_provenance_manifest_strip.py) |
| `C1191` | C1191 [MODEL]: Spectre-v1 Bounds-Check Bypass & Index Masking Guard. | model | [c1191_spectre_v1_secret_branch.py](../../../../challenges/c1191_spectre_v1_secret_branch.py) |
| `C1192` | C1192 [MODEL]: Cache-Bank Conflict / PortSmash SMT Port-Contention Guard. | model | [c1192_portsmash_cache_bank_conflict.py](../../../../challenges/c1192_portsmash_cache_bank_conflict.py) |
| `C1193` | C1193 [MODEL]: OpenID Connect Core 1.0 Sec 3.1.3.6 at_hash Access-Token Binding Guard. | model | [c1193_oidc_at_hash_omission.py](../../../../challenges/c1193_oidc_at_hash_omission.py) |
| `C1194` | C1194 [MODEL]: Sigstore/Rekor Inclusion-Proof IntegratedTime Window Check. | model | [c1194_sigstore_rekor_timestamp_bypass.py](../../../../challenges/c1194_sigstore_rekor_timestamp_bypass.py) |
| `C1195` | C1195 [MODEL]: TUF Freeze & Mix-and-Match Metadata Version Guard. | model | [c1195_tuf_freeze_mix_and_match.py](../../../../challenges/c1195_tuf_freeze_mix_and_match.py) |
| `C1196` | C1196 [MODEL]: MCP/A2A Cross-Agent Capability Escalation Guard (750th Milestone). | model | [c1196_mcp_a2a_capability_escalation.py](../../../../challenges/c1196_mcp_a2a_capability_escalation.py) |
| `C1197` | C1197 [MODEL]: Privacy Pass (RFC 9578) Key-Rotation & Unlinkability Guard. | model | [c1197_privacypass_unlinkability_guard.py](../../../../challenges/c1197_privacypass_unlinkability_guard.py) |
| `C1198` | C1198 [MODEL]: Oblivious HTTP (RFC 9458) Gateway HPKE Encapsulated-Key Replay Guard. | model | [c1198_ohttp_encap_replay_guard.py](../../../../challenges/c1198_ohttp_encap_replay_guard.py) |
| `C1199` | C1199 [MODEL]: zkML Fixed-Point Quantization Wraparound & Range-Check Guard. | model | [c1199_zkml_quantization_wraparound_guard.py](../../../../challenges/c1199_zkml_quantization_wraparound_guard.py) |
| `C1200` | C1200 [MODEL]: Cross-Chain Bridge Finality & Source-Chain-ID Domain Guard. | model | [c1200_cross_chain_bridge_finality_guard.py](../../../../challenges/c1200_cross_chain_bridge_finality_guard.py) |
| `C1201` | C1201 [MODEL]: Passkey / FIDO2 MDS Attestation Root-CA & AAGUID Policy Guard. | model | [c1201_passkey_attestation_ca_pinning_guard.py](../../../../challenges/c1201_passkey_attestation_ca_pinning_guard.py) |
| `C1202` | C1202 [MODEL]: Agentic MCP/A2A Capability-Token Attenuation Guard. | model | [c1202_agentic_tool_delegation_attenuation_guard.py](../../../../challenges/c1202_agentic_tool_delegation_attenuation_guard.py) |
| `C1203` | C1203 [MODEL]: SEV-SNP / TDX Attestation Report-Data Nonce Freshness Guard. | model | [c1203_sev_snp_tdx_attestation_nonce_guard.py](../../../../challenges/c1203_sev_snp_tdx_attestation_nonce_guard.py) |
| `C1204` | C1204 [MODEL]: TPM 2.0 Quote Replay & PCR Digest Binding Guard. | model | [c1204_tpm2_quote_replay_nonce_guard.py](../../../../challenges/c1204_tpm2_quote_replay_nonce_guard.py) |
| `C1205` | C1205 [MODEL]: Confidential AI TEE-Bound Model-Weight Integrity Guard. | model | [c1205_tee_model_weight_integrity_guard.py](../../../../challenges/c1205_tee_model_weight_integrity_guard.py) |
| `C1206` | C1206 [MODEL]: OpenID4VP Verifiable Presentation `nonce` & `aud` Replay Guard. | model | [c1206_openid4vp_nonce_aud_guard.py](../../../../challenges/c1206_openid4vp_nonce_aud_guard.py) |
| `C1207` | C1207 [MODEL]: Arm CCA / Realm `COSE_Sign1` Attestation Challenge & RIM/REM Guard. | model | [c1207_arm_cca_realm_token_guard.py](../../../../challenges/c1207_arm_cca_realm_token_guard.py) |
| `C1208` | C1208 [MODEL]: CXL 3.0 IDE Link-Encryption Key-Refresh & IV-Monotonicity Guard. | model | [c1208_cxl3_ide_iv_monotonic_guard.py](../../../../challenges/c1208_cxl3_ide_iv_monotonic_guard.py) |
| `C1209` | C1209 [MODEL]: WebAuthn PRF Extension Key-Separation & RP-ID Domain Guard. | model | [c1209_webauthn_prf_extension_domain_guard.py](../../../../challenges/c1209_webauthn_prf_extension_domain_guard.py) |
| `C1210` | C1210 [MODEL]: OIDC Back-Channel Logout Token `events` & `jti` Replay Guard. | model | [c1210_oidc_backchannel_logout_jti_guard.py](../../../../challenges/c1210_oidc_backchannel_logout_jti_guard.py) |
| `C1211` | C1211 [MODEL]: Sigstore Cosign Bundle Rekor SET & Inclusion-Proof Guard. | model | [c1211_cosign_bundle_rekor_set_guard.py](../../../../challenges/c1211_cosign_bundle_rekor_set_guard.py) |
| `C1212` | C1212 [MODEL]: Cloud KMS Envelope DEK Key-Version Pinning & Context Guard. | model | [c1212_kms_envelope_key_version_pin_guard.py](../../../../challenges/c1212_kms_envelope_key_version_pin_guard.py) |
| `C1213` | C1213 [MODEL]: Intel TDX MRTD / RTMR Quote-Measurement Pinning Guard. | model | [c1213_intel_tdx_mrtd_rtmr_guard.py](../../../../challenges/c1213_intel_tdx_mrtd_rtmr_guard.py) |
| `C1214` | C1214 [MODEL]: RISC-V Keystone / PMP Enclave Physical-Memory Isolation Guard. | model | [c1214_riscv_pmp_enclave_isolation_guard.py](../../../../challenges/c1214_riscv_pmp_enclave_isolation_guard.py) |
| `C1215` | C1215 [MODEL]: PCIe 6.0 Flit-Mode IDE Link-Stream Anti-Replay Guard. | model | [c1215_pcie6_flit_ide_replay_guard.py](../../../../challenges/c1215_pcie6_flit_ide_replay_guard.py) |
| `C1216` | C1216 [MODEL]: zkML ONNX Operator-Constraint Completeness Guard. | model | [c1216_zkml_onnx_op_completeness_guard.py](../../../../challenges/c1216_zkml_onnx_op_completeness_guard.py) |
| `C1217` | C1217 [MODEL]: DP-SGD Renyi Differential Privacy (RDP) Budget Accountant Guard. | model | [c1217_dpsgd_renyi_budget_accountant_guard.py](../../../../challenges/c1217_dpsgd_renyi_budget_accountant_guard.py) |
| `C1218` | C1218 [MODEL]: Federated Learning Secure-Aggregation Dropout-Mask Threshold Guard. | model | [c1218_fl_secagg_dropout_mask_guard.py](../../../../challenges/c1218_fl_secagg_dropout_mask_guard.py) |
| `C1219` | C1219 [MODEL]: Cross-Chain Intent/Solver Fill-Proof Replay Guard. | model | [c1219_intent_fill_proof_replay_guard.py](../../../../challenges/c1219_intent_fill_proof_replay_guard.py) |
| `C1220` | C1220 [MODEL]: Downfall / GDS AVX-Gather Stale-Register Microcode Mitigation Guard. | model | [c1220_downfall_gds_avx_gather_guard.py](../../../../challenges/c1220_downfall_gds_avx_gather_guard.py) |
| `C1221` | C1221 [MODEL]: Spectre-v2 / Retbleed IBPB & eIBRS Branch-Target Isolation Guard. | model | [c1221_spectre_v2_retbleed_ibpb_guard.py](../../../../challenges/c1221_spectre_v2_retbleed_ibpb_guard.py) |
| `C1222` | C1222 [MODEL]: Zenbleed / Inception Speculative Return-Stack Buffer (RSB) Guard. | model | [c1222_zenbleed_inception_ret_guard.py](../../../../challenges/c1222_zenbleed_inception_ret_guard.py) |
| `C1223` | C1223 [MODEL]: SPIFFE / SPIRE SVID Workload-Identity Trust-Domain Pinning Guard. | model | [c1223_spiffe_spire_svid_domain_guard.py](../../../../challenges/c1223_spiffe_spire_svid_domain_guard.py) |
| `C1224` | C1224 [MODEL]: SLSA v1.0 Provenance Builder-ID & Artifact-Digest Verification Guard. | model | [c1224_slsa_v1_provenance_builder_guard.py](../../../../challenges/c1224_slsa_v1_provenance_builder_guard.py) |
| `C1225` | C1225 [MODEL]: AWS Nitro Enclave PCR0 / PCR8 Attestation Pinning Guard. | model | [c1225_aws_nitro_enclave_pcr_guard.py](../../../../challenges/c1225_aws_nitro_enclave_pcr_guard.py) |
| `C1226` | C1226 [MODEL]: FIDO2 / WebAuthn Cross-Origin Iframe `crossOrigin` & Origin Guard. | model | [c1226_fido2_cross_origin_iframe_guard.py](../../../../challenges/c1226_fido2_cross_origin_iframe_guard.py) |
| `C1227` | C1227 [MODEL]: Signal Sealed-Sender Certificate Expiry & Trust-Root Guard. | model | [c1227_sealed_sender_cert_expiry_guard.py](../../../../challenges/c1227_sealed_sender_cert_expiry_guard.py) |
| `C1228` | C1228 [MODEL]: Confidential Space OIDC `hwmodel` & `swname` Attestation Guard. | model | [c1228_confidential_space_oidc_hwmodel_guard.py](../../../../challenges/c1228_confidential_space_oidc_hwmodel_guard.py) |
| `C1229` | C1229 [MODEL]: TPM 2.0 `NV_WriteLock` Monotonic Rollback-Counter Guard. | model | [c1229_tpm2_nv_monotonic_counter_guard.py](../../../../challenges/c1229_tpm2_nv_monotonic_counter_guard.py) |
| `C1230` | C1230 [MODEL]: Agentic MCP Tool-Schema Integrity & Rug-Pull Pinning Guard. | model | [c1230_agentic_mcp_tool_schema_pin_guard.py](../../../../challenges/c1230_agentic_mcp_tool_schema_pin_guard.py) |
| `C1231` | C1231 [MODEL]: Cross-Rollup L1-to-L2 Message-Nonce Monotonicity Guard. | model | [c1231_l1_to_l2_message_nonce_guard.py](../../../../challenges/c1231_l1_to_l2_message_nonce_guard.py) |
| `C1232` | C1232 [MODEL]: Sigstore Fulcio OIDC `issuer` & `subject` SAN Pinning Guard. | model | [c1232_fulcio_oidc_issuer_subject_guard.py](../../../../challenges/c1232_fulcio_oidc_issuer_subject_guard.py) |
| `C1233` | C1233 [MODEL]: Cosign Keyless Bundle Verification (OIDC + Rekor + Artifact Digest). | model | [c1233_cosign_keyless_rekor_bundle_guard.py](../../../../challenges/c1233_cosign_keyless_rekor_bundle_guard.py) |
| `C1234` | C1234 [MODEL]: AMD SEV-SNP `SNP_REPORT` `POLICY.DEBUG == 0` & `VMPL == 0` Guard. | model | [c1234_sev_snp_policy_debug_vmpl_guard.py](../../../../challenges/c1234_sev_snp_policy_debug_vmpl_guard.py) |
| `C1235` | C1235 [MODEL]: Intel SGX `MRSIGNER` & `ISVSVN` Minimum-Version Guard. | model | [c1235_sgx_mrsigner_isvsvn_guard.py](../../../../challenges/c1235_sgx_mrsigner_isvsvn_guard.py) |
| `C1236` | C1236 [MODEL]: Hardware PUF Helper-Data Fuzzy-Extractor MAC Integrity Guard. | model | [c1236_puf_helper_data_mac_guard.py](../../../../challenges/c1236_puf_helper_data_mac_guard.py) |
| `C1237` | C1237 [MODEL]: HTTP Message Signatures (RFC 9421) Covered-Component Guard. | model | [c1237_http_msg_sig_rfc9421_guard.py](../../../../challenges/c1237_http_msg_sig_rfc9421_guard.py) |
| `C1238` | C1238 [MODEL]: OAuth 2.1 PAR (RFC 9126) `request_uri` Single-Use & Client-Binding Guard. | model | [c1238_oauth21_par_request_uri_guard.py](../../../../challenges/c1238_oauth21_par_request_uri_guard.py) |
| `C1239` | C1239 [MODEL]: ACME (RFC 8555) `keyAuthorization` Token-Binding Guard. | model | [c1239_acme_key_authorization_guard.py](../../../../challenges/c1239_acme_key_authorization_guard.py) |
| `C1240` | C1240 [MODEL]: Sigstore SBOM Attestation Digest-Pinning Guard. | model | [c1240_sigstore_sbom_digest_pin_guard.py](../../../../challenges/c1240_sigstore_sbom_digest_pin_guard.py) |
| `C1241` | C1241 [MODEL]: TUF Delegation Path-Pattern & Threshold-Role Guard. | model | [c1241_tuf_delegation_path_glob_guard.py](../../../../challenges/c1241_tuf_delegation_path_glob_guard.py) |
| `C1242` | C1242 [MODEL]: EIP-712 `verifyingContract` Domain-Separator Binding Guard. | model | [c1242_eip712_verifying_contract_guard.py](../../../../challenges/c1242_eip712_verifying_contract_guard.py) |
| `C1243` | C1243 [MODEL]: Federated Learning Byzantine-Robust Median Aggregation Guard. | model | [c1243_federated_learning_krum_byzantine_guard.py](../../../../challenges/c1243_federated_learning_krum_byzantine_guard.py) |
| `C1244` | C1244 [MODEL]: Intel SGX DCAP Quote `TCB_STATUS` Up-to-Date Policy Guard. | model | [c1244_sgx_epid_dcap_tcb_status_guard.py](../../../../challenges/c1244_sgx_epid_dcap_tcb_status_guard.py) |
| `C1245` | C1245 [MODEL]: AMD SEV-SNP Guest `MEASUREMENT` & `VMSA` Launch-Digest Guard. | model | [c1245_sev_snp_guest_vmsa_digest_guard.py](../../../../challenges/c1245_sev_snp_guest_vmsa_digest_guard.py) |
| `C1246` | EVM precompile out-of-gas (OOG) silent failure attack. | model | [c1246_evm_precompile_oog_silent_fail.py](../../../../challenges/c1246_evm_precompile_oog_silent_fail.py) |
| `C1247` | MCP tool-poisoning rug-pull manifest hash mismatch attack. | model | [c1247_mcp_tool_poisoning_rug_pull.py](../../../../challenges/c1247_mcp_tool_poisoning_rug_pull.py) |
| `C1248` | Model weight pickle RCE vs HMAC-verified SafeTensors header. | model | [c1248_model_weight_pickle_rce.py](../../../../challenges/c1248_model_weight_pickle_rce.py) |
| `C1249` | Spectre-RSB underflow speculative return-target hijacking attack. | model | [c1249_spectre_rsb_underflow.py](../../../../challenges/c1249_spectre_rsb_underflow.py) |
| `C1250` | CORS Origin: null with Allow-Credentials leak attack. | model | [c1250_cors_null_origin_credentials_leak.py](../../../../challenges/c1250_cors_null_origin_credentials_leak.py) |
| `C1251` | GitHub Actions pull_request_target untrusted checkout attack. | model | [c1251_gha_pull_request_target_artifact.py](../../../../challenges/c1251_gha_pull_request_target_artifact.py) |
| `C1252` | X.509 NameConstraints SAN bypass attack. | model | [c1252_x509_name_constraints_sct_bypass.py](../../../../challenges/c1252_x509_name_constraints_sct_bypass.py) |
| `C1253` | postMessage wildcard targetOrigin leak vs exact origin pinning. | model | [c1253_postmessage_origin_wildcard.py](../../../../challenges/c1253_postmessage_origin_wildcard.py) |
| `C1254` | Seccomp TOCTOU user-pointer race vs kernel-copied buffer guard. | model | [c1254_seccomp_toctou_pointer_race.py](../../../../challenges/c1254_seccomp_toctou_pointer_race.py) |
| `C1255` | Container cgroup release_agent escape vs CAP_SYS_ADMIN drop guard. | model | [c1255_container_cgroup_release_agent_escape.py](../../../../challenges/c1255_container_cgroup_release_agent_escape.py) |
| `C1256` | HLS #EXT-X-KEY URI SSRF attack and scheme/host guard. | model | [c1256_hls_ext_x_key_ssrf.py](../../../../challenges/c1256_hls_ext_x_key_ssrf.py) |
| `C1257` | Polyglot PNG+ZIP parser confusion attack. | model | [c1257_polyglot_png_zip_confusion.py](../../../../challenges/c1257_polyglot_png_zip_confusion.py) |
| `C1258` | Trojan Source Unicode BiDi override (U+202E) attack. | model | [c1258_trojan_source_bidi_override.py](../../../../challenges/c1258_trojan_source_bidi_override.py) |
| `C1259` | HTTP/2 CONTINUATION flood DoS attack and frame-limit guard. | model | [c1259_http2_continuation_flood.py](../../../../challenges/c1259_http2_continuation_flood.py) |
| `C1260` | Page-table entry (PTE) U/S & NX bitflip SMEP/SMAP bypass attack. | model | [c1260_pte_bitflip_smep_smap.py](../../../../challenges/c1260_pte_bitflip_smep_smap.py) |
| `C1261` | Zip-Slip path traversal and symlink escape attack. | model | [c1261_zip_slip_symlink_escape.py](../../../../challenges/c1261_zip_slip_symlink_escape.py) |
| `C1262` | DNS rebinding TTL=0 SSRF attack and IP-pinning guard. | model | [c1262_dns_rebinding_ttl0_ssrf.py](../../../../challenges/c1262_dns_rebinding_ttl0_ssrf.py) |
| `C1263` | TCP off-path blind RST injection vs RFC 5961 exact-SEQ + PRF ISN guard. | model | [c1263_tcp_offpath_blind_rst_injection.py](../../../../challenges/c1263_tcp_offpath_blind_rst_injection.py) |
| `C1264` | Thunderbolt pre-boot DMA evil-maid attack vs IOMMU/DMAR guard. | model | [c1264_thunderbolt_preboot_dma_evil_maid.py](../../../../challenges/c1264_thunderbolt_preboot_dma_evil_maid.py) |
| `C1265` | Store-to-load forwarding (STLF) 4K-aliasing timing stall attack. | model | [c1265_stlf_4k_aliasing_stall.py](../../../../challenges/c1265_stlf_4k_aliasing_stall.py) |
| `C1266` | RISC-V mstatus.MPRV privilege-escalation guard. | model | [c1266_riscv_mstatus_mprv_privilege_escalation.py](../../../../challenges/c1266_riscv_mstatus_mprv_privilege_escalation.py) |
| `C1267` | PCIe ACS P2P IOMMU bypass attack and ACS enforcement guard. | model | [c1267_pcie_acs_p2p_iommu_bypass.py](../../../../challenges/c1267_pcie_acs_p2p_iommu_bypass.py) |
| `C1268` | HTTP CL.TE request smuggling attack and RFC 9112 rejection guard. | model | [c1268_http_cl_te_request_smuggling.py](../../../../challenges/c1268_http_cl_te_request_smuggling.py) |
| `C1269` | SSRF IPv6-mapped IPv4 loopback (::ffff:127.0.0.1) bypass attack. | model | [c1269_ssrf_ipv6_mapped_loopback_bypass.py](../../../../challenges/c1269_ssrf_ipv6_mapped_loopback_bypass.py) |
| `C1270` | EVM CREATE2 metamorphic contract swap attack. | model | [c1270_evm_create2_metamorphic_swap.py](../../../../challenges/c1270_evm_create2_metamorphic_swap.py) |
| `C1271` | INT_MIN abs(-2^31) signedness overflow attack. | model | [c1271_int_min_abs_signedness_overflow.py](../../../../challenges/c1271_int_min_abs_signedness_overflow.py) |
| `C1272` | YAML !!python/object/apply deserialization RCE attack. | model | [c1272_yaml_python_object_deser_rce.py](../../../../challenges/c1272_yaml_python_object_deser_rce.py) |
| `C1273` | Unicode NFKC Kelvin sign (U+212A) auth/allowlist bypass attack. | model | [c1273_unicode_nfkc_kelvin_auth_bypass.py](../../../../challenges/c1273_unicode_nfkc_kelvin_auth_bypass.py) |
| `C1274` | AVX-512 frequency-throttling power/timing leak attack. | model | [c1274_avx512_frequency_throttling_leak.py](../../../../challenges/c1274_avx512_frequency_throttling_leak.py) |
| `C1275` | PortSmash SMT execution-port contention side-channel attack. | model | [c1275_portsmash_btb_smt_contention.py](../../../../challenges/c1275_portsmash_btb_smt_contention.py) |
| `C1276` | Stride prefetcher secret-dependent memory-access leak attack. | model | [c1276_stride_prefetcher_secret_leak.py](../../../../challenges/c1276_stride_prefetcher_secret_leak.py) |
| `C1277` | TPM 2.0 S3 sleep PCR reset/replay attack vs PCR-sealed policy. | model | [c1277_tpm2_s3_sleep_pcr_reset.py](../../../../challenges/c1277_tpm2_s3_sleep_pcr_reset.py) |
| `C1278` | HTTP/2 h2c cleartext upgrade smuggling attack. | model | [c1278_http2_h2c_cleartext_smuggling.py](../../../../challenges/c1278_http2_h2c_cleartext_smuggling.py) |
| `C1279` | WebSocket Cross-Site WebSocket Hijacking (CSWSH) origin guard. | model | [c1279_websocket_cswsh_origin_bypass.py](../../../../challenges/c1279_websocket_cswsh_origin_bypass.py) |
| `C1280` | Tomcat semicolon (;) path-normalization bypass attack. | model | [c1280_tomcat_semicolon_path_norm_bypass.py](../../../../challenges/c1280_tomcat_semicolon_path_norm_bypass.py) |
| `C1281` | EVM tx.origin phishing attack vs msg.sender authorization guard. | model | [c1281_evm_tx_origin_phishing.py](../../../../challenges/c1281_evm_tx_origin_phishing.py) |
| `C1282` | npm postinstall build-hook RCE vs --ignore-scripts + SHA-256 guard. | model | [c1282_npm_postinstall_build_hook_rce.py](../../../../challenges/c1282_npm_postinstall_build_hook_rce.py) |
| `C1283` | ReDoS catastrophic backtracking vs linear-time regex guard. | model | [c1283_redos_catastrophic_backtracking.py](../../../../challenges/c1283_redos_catastrophic_backtracking.py) |
| `C1284` | /tmp symlink O_CREAT race vs O_CREAT \\| O_EXCL \\| O_NOFOLLOW guard. | model | [c1284_tmp_symlink_o_creat_race.py](../../../../challenges/c1284_tmp_symlink_o_creat_race.py) |
| `C1285` | Spectre-BTI (v2) Branch Target Buffer (BTB) poisoning attack. | model | [c1285_spectre_bti_btb_history.py](../../../../challenges/c1285_spectre_bti_btb_history.py) |

## medium (75)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1286` | 2-Level X.509 v3 Root CA -> Leaf Ed25519 Certificate Chain Verification | model | [c1286_x509_ca_chain_verify.py](../../../../challenges/c1286_x509_ca_chain_verify.py) |
| `C1287` | BIP-32 HD Wallet Non-Hardened Child Private-Key Escalation to Master Key | model | [c1287_bip32_nonhardened_key_escalation.py](../../../../challenges/c1287_bip32_nonhardened_key_escalation.py) |
| `C1288` | Cross-Chain Transaction Signature Replay vs. EIP-155 Chain-ID Domain Binding | model | [c1288_cross_chain_replay_eip155.py](../../../../challenges/c1288_cross_chain_replay_eip155.py) |
| `C1289` | OAuth 2.0 / OIDC Missing PKCE `code_verifier` Code-Interception Attack | model | [c1289_oauth2_pkce_code_interception.py](../../../../challenges/c1289_oauth2_pkce_code_interception.py) |
| `C1290` | Hardware Enclave Remote-Attestation Quote Replay vs. Fresh Nonce Binding | model | [c1290_enclave_attestation_replay.py](../../../../challenges/c1290_enclave_attestation_replay.py) |
| `C1291` | JWT `kid` Path-Traversal Empty-Key (`/dev/null`) HMAC Forgery | model | [c1291_jwt_kid_path_traversal.py](../../../../challenges/c1291_jwt_kid_path_traversal.py) |
| `C1292` | DNSSEC NSEC Cleartext Zone-Walking Enumeration vs. NSEC3 Salted Hashes | model | [c1292_dnssec_nsec_zone_walking.py](../../../../challenges/c1292_dnssec_nsec_zone_walking.py) |
| `C1293` | JWT Embedded `jwk` Header Self-Signed Key Injection (CVE-2018-0114) | model | [c1293_jwt_jwk_header_injection.py](../../../../challenges/c1293_jwt_jwk_header_injection.py) |
| `C1294` | Kerberos AS-REP Roasting (Pre-Auth Disabled) vs. Pre-Auth + High-Entropy Key | attack | [c1294_kerberos_asrep_roasting.py](../../../../challenges/c1294_kerberos_asrep_roasting.py) |
| `C1295` | Multisig / Threshold Quorum Duplicate-Signer Bypass vs. Unique-Signer Set | model | [c1295_multisig_duplicate_signer_quorum.py](../../../../challenges/c1295_multisig_duplicate_signer_quorum.py) |
| `C1296` | Merkle Inclusion Proof Unpinned Self-Signed Root Forgery vs. Pinned Root | model | [c1296_merkle_unpinned_root_forgery.py](../../../../challenges/c1296_merkle_unpinned_root_forgery.py) |
| `C1297` | Export-Grade Symmetric Key-Length Truncation (12-Bit Key vs. 128-Bit AES) | model | [c1297_export_key_truncation_bruteforce.py](../../../../challenges/c1297_export_key_truncation_bruteforce.py) |
| `C1298` | WebAuthn / FIDO2 Missing `rpIdHash` Verification Phishing | model | [c1298_webauthn_fido2_missing_rp_id_hash_phishing.py](../../../../challenges/c1298_webauthn_fido2_missing_rp_id_hash_phishing.py) |
| `C1299` | TPM 2.0 Remote Attestation Quote Missing Nonce Replay | model | [c1299_tpm_ek_ak_missing_aik_quote_nonce_replay.py](../../../../challenges/c1299_tpm_ek_ak_missing_aik_quote_nonce_replay.py) |
| `C1300` | SAML / XML-DSig Signature Wrapping (XSW) Reference-ID Confusion | model | [c1300_saml_xml_signature_wrapping_xsw.py](../../../../challenges/c1300_saml_xml_signature_wrapping_xsw.py) |
| `C1301` | Kerberos AS-REP Roasting (`DONT_REQUIRE_PREAUTH`) Offline Cracking | model | [c1301_kerberos_asrep_roasting_preauth_disabled.py](../../../../challenges/c1301_kerberos_asrep_roasting_preauth_disabled.py) |
| `C1302` | DNSSEC `NSEC` Zone-Walking Enumeration vs. `NSEC3` Salted Hashing | model | [c1302_dnssec_nsec_zone_walking.py](../../../../challenges/c1302_dnssec_nsec_zone_walking.py) |
| `C1303` | BIP-32 HD Wallet Non-Hardened Child-to-Parent Key Recovery | model | [c1303_bip32_nonhardened_parent_key_recovery.py](../../../../challenges/c1303_bip32_nonhardened_parent_key_recovery.py) |
| `C1304` | ACME (RFC 8555) HTTP-01 Missing JWK Thumbprint Binding | model | [c1304_acme_http01_missing_key_auth_thumbprint.py](../../../../challenges/c1304_acme_http01_missing_key_auth_thumbprint.py) |
| `C1305` | Hybrid File-Encryption (`age`-Style) File-Key Reuse | model | [c1305_age_stanza_file_key_reuse_cross_file.py](../../../../challenges/c1305_age_stanza_file_key_reuse_cross_file.py) |
| `C1306` | WebAuthn / Passkey Clone-Detector `signCount` Rollback | model | [c1306_webauthn_signcount_rollback_clone.py](../../../../challenges/c1306_webauthn_signcount_rollback_clone.py) |
| `C1307` | NTLM Relay Without TLS Channel-Binding Token (CBT) / MIC | model | [c1307_ntlm_relay_missing_mic_channel_binding.py](../../../../challenges/c1307_ntlm_relay_missing_mic_channel_binding.py) |
| `C1308` | Legacy PKZIP Known-Plaintext 96-bit Key-State Inversion | model | [c1308_zip_crc32_known_plaintext_key_recovery.py](../../../../challenges/c1308_zip_crc32_known_plaintext_key_recovery.py) |
| `C1309` | JWT `kid` Header Path-Traversal / SQLi Key Confusion | model | [c1309_jwt_kid_sql_injection_key_confusion.py](../../../../challenges/c1309_jwt_kid_sql_injection_key_confusion.py) |
| `C1310` | OCSP Stapling Expired nextUpdate Revoked-Cert Replay | model | [c1310_ocsp_stapling_expired_response_replay.py](../../../../challenges/c1310_ocsp_stapling_expired_response_replay.py) |
| `C1311` | TUF Mix-and-Match Attack Without Snapshot Metadata Binding | attack | [c1311_tuf_mix_and_match_snapshot_mismatch.py](../../../../challenges/c1311_tuf_mix_and_match_snapshot_mismatch.py) |
| `C1312` | SLSA Build Provenance Unpinned builder.id Spoofing | model | [c1312_slsa_provenance_unpinned_builder_id.py](../../../../challenges/c1312_slsa_provenance_unpinned_builder_id.py) |
| `C1313` | Keyless Cosign Missing OIDC Issuer & Subject Pinning | model | [c1313_cosign_keyless_missing_oidc_issuer_pin.py](../../../../challenges/c1313_cosign_keyless_missing_oidc_issuer_pin.py) |
| `C1314` | TEE / SGX Remote Attestation Missing MRENCLAVE Pinning | model | [c1314_sgx_enclave_missing_mrenclave_check.py](../../../../challenges/c1314_sgx_enclave_missing_mrenclave_check.py) |
| `C1315` | AMD SEV-SNP Attestation Missing Minimum TCB_VERSION Check | model | [c1315_amd_sev_snp_missing_tcb_version_check.py](../../../../challenges/c1315_amd_sev_snp_missing_tcb_version_check.py) |
| `C1316` | WPA2 KRACK Key Reinstallation Attack (PTK Nonce Reset PN=0) | attack | [c1316_wpa2_krack_ptk_nonce_reinstall_zero.py](../../../../challenges/c1316_wpa2_krack_ptk_nonce_reinstall_zero.py) |
| `C1317` | Zcash Sapling Diversified Generator Non-Identity Check | model | [c1317_zcash_sapling_diversified_base_check.py](../../../../challenges/c1317_zcash_sapling_diversified_base_check.py) |
| `C1318` | EIP-712 Typed-Data Signature Missing `chainId` Cross-Chain Replay | attack | [c1318_eip712_missing_chainid_cross_chain_replay.py](../../../../challenges/c1318_eip712_missing_chainid_cross_chain_replay.py) |
| `C1319` | Federated Learning Deep Leakage from Gradients (Single-Batch Inversion) | attack | [c1319_federated_learning_gradient_inversion_dlg.py](../../../../challenges/c1319_federated_learning_gradient_inversion_dlg.py) |
| `C1320` | Spectre-v1 Speculative Bounds-Check Bypass vs. Constant-Time Index Masking | model | [c1320_spectre_v1_bounds_check_bypass_mask.py](../../../../challenges/c1320_spectre_v1_bounds_check_bypass_mask.py) |
| `C1321` | X.509 Name Constraints Bypass via CN-Only / SAN Confusion | model | [c1321_x509_name_constraints_san_cn_bypass.py](../../../../challenges/c1321_x509_name_constraints_san_cn_bypass.py) |
| `C1322` | WebAuthn / FIDO2 Missing `rpIdHash` & `origin` Verification Bypass | model | [c1322_auth_webauthn_fido2_rpid_origin_confusion.py](../../../../challenges/c1322_auth_webauthn_fido2_rpid_origin_confusion.py) |
| `C1323` | TEE (SGX/TDX/SEV-SNP) Attestation Quote Replay Without Fresh Nonce | model | [c1323_hw_tee_sgx_sev_attestation_quote_replay.py](../../../../challenges/c1323_hw_tee_sgx_sev_attestation_quote_replay.py) |
| `C1324` | Cloud KMS Envelope Encryption Confused-Deputy Without `EncryptionContext` | model | [c1324_cloud_kms_envelope_confused_deputy_aad.py](../../../../challenges/c1324_cloud_kms_envelope_confused_deputy_aad.py) |
| `C1325` | SAML 2.0 XML Signature Wrapping (XSW) Assertion-Identity Confusion | model | [c1325_auth_saml_xml_signature_wrapping_xsw.py](../../../../challenges/c1325_auth_saml_xml_signature_wrapping_xsw.py) |
| `C1326` | C2PA Cryptographic Media Provenance Stripping & Asset-Hash Rebinding | model | [c1326_provenance_c2pa_metadata_stripping_rebinding.py](../../../../challenges/c1326_provenance_c2pa_metadata_stripping_rebinding.py) |
| `C1327` | C1327 [MODEL]: WebAuthn Level 2 Sec 6.1 Binary authenticatorData UV Flag & RP-ID Guard. | model | [c1327_webauthn_uv_rpid.py](../../../../challenges/c1327_webauthn_uv_rpid.py) |
| `C1328` | C1328 [MODEL]: OAuth2 DPoP (RFC 9449) Sender-Constrained Proof Verification & Binding. | model | [c1328_oauth2_dpop_token_binding.py](../../../../challenges/c1328_oauth2_dpop_token_binding.py) |
| `C1329` | ECC EM Multivariate Gaussian Template Attack & Coron Scalar Blinding Control. | model | [c1329_ecc_em_template.py](../../../../challenges/c1329_ecc_em_template.py) |
| `C1330` | C1330 [MODEL]: SAML 2.0 XML Comment-Truncation (CVE-2017-11427) Canonicalization Guard. | model | [c1330_saml_xsw_comment_splitting.py](../../../../challenges/c1330_saml_xsw_comment_splitting.py) |
| `C1331` | C1331 [MODEL]: Confidential GPU (CC-On PCIe) Bounce-Buffer DMA Anti-Replay Guard. | model | [c1331_confidential_gpu_pcie_dma_guard.py](../../../../challenges/c1331_confidential_gpu_pcie_dma_guard.py) |
| `C1332` | C1332 [MODEL]: Confidential AI KV-Cache Multi-Tenant Enclave Isolation Guard. | model | [c1332_confidential_ai_kv_cache_isolation.py](../../../../challenges/c1332_confidential_ai_kv_cache_isolation.py) |
| `C1333` | Ethereum ecrecover secp256k1 ECDSA verification and zero-address guard. | model | [c1333_ethereum_ecrecover_nonzero_guard.py](../../../../challenges/c1333_ethereum_ecrecover_nonzero_guard.py) |
| `C1334` | ERC-2612 EIP-712 Permit digest, ECDSA verification, nonce, and deadline. | model | [c1334_erc2612_permit_deadline_nonce_guard.py](../../../../challenges/c1334_erc2612_permit_deadline_nonce_guard.py) |
| `C1335` | Sigstore transparency log checkpoint Ed25519 cosignature verification. | model | [c1335_sigstore_tlog_checkpoint_cosig_guard.py](../../../../challenges/c1335_sigstore_tlog_checkpoint_cosig_guard.py) |
| `C1336` | Intel TDX TDREPORT MRTD/RTMR measurement and Ed25519 quote verification. | model | [c1336_intel_tdx_tdreport_mrtd_rtmr_guard.py](../../../../challenges/c1336_intel_tdx_tdreport_mrtd_rtmr_guard.py) |
| `C1337` | RISC-V PMP lock-bit and TOR/NAPOT range-matching enforcement. | model | [c1337_riscv_pmp_lock_tor_bypass_guard.py](../../../../challenges/c1337_riscv_pmp_lock_tor_bypass_guard.py) |
| `C1338` | Optimistic bridge Merkle inclusion proof and challenge-window guard. | model | [c1338_optimistic_bridge_challenge_window_guard.py](../../../../challenges/c1338_optimistic_bridge_challenge_window_guard.py) |
| `C1339` | AI agent capability token with HMAC-SHA256 caveat attenuation. | model | [c1339_ai_agent_capability_token_guard.py](../../../../challenges/c1339_ai_agent_capability_token_guard.py) |
| `C1340` | WebAuthn P-256 assertion verification and signCount monotonicity guard. | model | [c1340_webauthn_backup_signcount_guard.py](../../../../challenges/c1340_webauthn_backup_signcount_guard.py) |
| `C1341` | Spectre-v1 bounds-bypass speculative cache side-channel attack. | attack | [c1341_spectre_v1_bounds_bypass_attack.py](../../../../challenges/c1341_spectre_v1_bounds_bypass_attack.py) |
| `C1342` | SLSA Provenance Materials / Subject Digest Substitution Attack | attack | [c1342_slsa_materials_substitution_attack.py](../../../../challenges/c1342_slsa_materials_substitution_attack.py) |
| `C1343` | SAML XML Signature Wrapping (XSW) assertion-binding attack. | attack | [c1343_saml_xsw_wrapping_attack.py](../../../../challenges/c1343_saml_xsw_wrapping_attack.py) |
| `C1344` | OAuth redirect_uri prefix-match open-redirect attack. | attack | [c1344_oauth_redirect_open_redirect_attack.py](../../../../challenges/c1344_oauth_redirect_open_redirect_attack.py) |
| `C1345` | PCIe IDE TLP replay/rollback attack with AES-GCM counter guard. | attack | [c1345_pcie_ide_replay_rollback_attack.py](../../../../challenges/c1345_pcie_ide_replay_rollback_attack.py) |
| `C1346` | SEV-SNP / TDX host rollback attack with AES-GCM and monotonic counter. | attack | [c1346_sev_tdx_host_rollback_attack.py](../../../../challenges/c1346_sev_tdx_host_rollback_attack.py) |
| `C1347` | ARM CCA Realm attestation token substitution attack. | attack | [c1347_arm_cca_realm_token_substitution_attack.py](../../../../challenges/c1347_arm_cca_realm_token_substitution_attack.py) |
| `C1348` | RAG indirect prompt injection trust-boundary HMAC guard. | attack | [c1348_rag_indirect_prompt_injection_attack.py](../../../../challenges/c1348_rag_indirect_prompt_injection_attack.py) |
| `C1349` | OIDC id_token nonce omission replay attack. | attack | [c1349_oidc_id_token_nonce_omission_attack.py](../../../../challenges/c1349_oidc_id_token_nonce_omission_attack.py) |
| `C1350` | WebAuthn rpIdHash subdomain mismatch attack. | attack | [c1350_webauthn_rpid_hash_subdomain_attack.py](../../../../challenges/c1350_webauthn_rpid_hash_subdomain_attack.py) |
| `C1351` | AWS IMDSv1 SSRF credential exfiltration vs IMDSv2 session-token guard. | attack | [c1351_imdsv1_ssrf_token_exfil_attack.py](../../../../challenges/c1351_imdsv1_ssrf_token_exfil_attack.py) |
| `C1352` | DNSSEC DS delegation-chain stripping attack. | attack | [c1352_dnssec_ds_chain_stripping_attack.py](../../../../challenges/c1352_dnssec_ds_chain_stripping_attack.py) |
| `C1353` | Deterministic DB encryption frequency leakage vs randomized AES-GCM. | attack | [c1353_deterministic_db_frequency_leak_attack.py](../../../../challenges/c1353_deterministic_db_frequency_leak_attack.py) |
| `C1354` | Dependency confusion public-registry hijack attack. | attack | [c1354_dependency_confusion_registry_attack.py](../../../../challenges/c1354_dependency_confusion_registry_attack.py) |
| `C1355` | Mutable Git tag hijack vs immutable commit OID pinning. | attack | [c1355_mutable_git_tag_hijack_attack.py](../../../../challenges/c1355_mutable_git_tag_hijack_attack.py) |
| `C1356` | C2PA hard-binding asset hash mismatch attack. | attack | [c1356_c2pa_hard_binding_hash_mismatch_attack.py](../../../../challenges/c1356_c2pa_hard_binding_hash_mismatch_attack.py) |
| `C1357` | NTP clock step-back replay attack vs NTS AEAD + monotonicity guard. | attack | [c1357_ntp_clock_stepback_replay_attack.py](../../../../challenges/c1357_ntp_clock_stepback_replay_attack.py) |
| `C1358` | Cold-Boot DRAM Remanence Key-Schedule Recovery Attack | attack | [c1358_cold_boot_dram_remanence_attack.py](../../../../challenges/c1358_cold_boot_dram_remanence_attack.py) |
| `C1359` | OAuth 2.0 DPoP (RFC 9449) ath access-token hash omission + vector. | attack | [c1359_oauth2_dpop_ath_omission_attack.py](../../../../challenges/c1359_oauth2_dpop_ath_omission_attack.py) |
| `C1360` | SPI flash XIP TOCTOU swap attack vs SRAM copy-then-verify guard. | attack | [c1360_spi_flash_xip_toctou_swap_attack.py](../../../../challenges/c1360_spi_flash_xip_toctou_swap_attack.py) |

## hard (8)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1361` | WebAuthn / Passkey Missing `rpIdHash` & `origin` Phishing Relay Attack | attack | [c1361_webauthn_rpid_relay.py](../../../../challenges/c1361_webauthn_rpid_relay.py) |
| `C1362` | Merkle Tree Internal-Node / Leaf Domain-Confusion Second-Preimage Forgery | attack | [c1362_merkle_leaf_node_confusion.py](../../../../challenges/c1362_merkle_leaf_node_confusion.py) |
| `C1363` | SAML XML Signature Wrapping (XSW) — Signed-Element Detachment Bypass | attack | [c1363_saml_xsw_signature_wrapping.py](../../../../challenges/c1363_saml_xsw_signature_wrapping.py) |
| `C1364` | X.509 Certificate Chain `BasicConstraints(CA:FALSE)` Leaf-as-CA Bypass | attack | [c1364_x509_basic_constraints_ca_false.py](../../../../challenges/c1364_x509_basic_constraints_ca_false.py) |
| `C1365` | JWT `jku` Untrusted JWKS SSRF & RS256 Key-Substitution Forgery | attack | [c1365_jwt_jku_untrusted_jwks_ssrf_forgery.py](../../../../challenges/c1365_jwt_jku_untrusted_jwks_ssrf_forgery.py) |
| `C1366` | Sigstore Fulcio/Rekor Missing Transparency-Log Inclusion Proof | attack | [c1366_sigstore_fulcio_rekor_missing_inclusion.py](../../../../challenges/c1366_sigstore_fulcio_rekor_missing_inclusion.py) |
| `C1367` | TUF Software-Update Freeze Attack via Ignored Timestamp Expiry | attack | [c1367_tuf_freeze_attack_missing_timestamp_exp.py](../../../../challenges/c1367_tuf_freeze_attack_missing_timestamp_exp.py) |
| `C1368` | LoRA adapter sleeper backdoor vs Ed25519 weight-hash + norm guard. | attack | [c1368_lora_adapter_sleeper_backdoor_attack.py](../../../../challenges/c1368_lora_adapter_sleeper_backdoor_attack.py) |

## advanced (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1369` | C1369 [MODEL]: Rowhammer Bit-Flip Fault on Key Schedule (CRC/MAC Integrity). | model | [c1369_rowhammer_bitflip_key_fault.py](../../../../challenges/c1369_rowhammer_bitflip_key_fault.py) |

## extra (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1370` | MCP sampling/elicitation prompt exfiltration guard. | model | [c1370_mcp_sampling_elicitation_exfil.py](../../../../challenges/c1370_mcp_sampling_elicitation_exfil.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
