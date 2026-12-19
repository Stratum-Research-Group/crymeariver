# Chapter 2 · `PROT` — Protocol cryptanalysis (TLS, SSH, QUIC, Noise, HPKE, E2EE, PAKE)

**Volume IV** · chapter 2 of 6 · block `PROT` · `C947`–`C1034` · 88 items

Domain as the registry defines it: Protocol cryptanalysis (TLS, SSH, QUIC, Noise, HPKE, E2EE, PAKE).

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/TLS_SSH_QUIC_AND_TRANSPORT.md](../../../../docs/TLS_SSH_QUIC_AND_TRANSPORT.md) · [docs/E2EE_AND_IDENTITY.md](../../../../docs/E2EE_AND_IDENTITY.md)

Tiers present: easy 23 · medium 53 · hard 10 · advanced 2

Tiers absent: extra

Kind: attack 84 · model 4

## easy (23)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C947` | DTLS Stateless Cookie-Exchange DoS Guard | attack | [c947_dtls_cookie_exchange_stateless_dos.py](../../../../challenges/c947_dtls_cookie_exchange_stateless_dos.py) |
| `C948` | Bluetooth KNOB Entropy-Length Downgrade Attack | attack | [c948_bluetooth_ble_knob_entropy_downgrade.py](../../../../challenges/c948_bluetooth_ble_knob_entropy_downgrade.py) |
| `C949` | HPKE (RFC 9180) Export Context-Binding Omission | attack | [c949_hpke_rfc9180_export_context_binding.py](../../../../challenges/c949_hpke_rfc9180_export_context_binding.py) |
| `C950` | Noise Protocol IK KCI Ephemeral-Key Binding Guard | attack | [c950_noise_protocol_ik_kci_ephemeral_binding.py](../../../../challenges/c950_noise_protocol_ik_kci_ephemeral_binding.py) |
| `C951` | WireGuard Under-Load Cookie (mac2) Verification Bypass | attack | [c951_wireguard_cookie_mac2_under_load_dos.py](../../../../challenges/c951_wireguard_cookie_mac2_under_load_dos.py) |
| `C952` | SSH CA Certificate Empty-Principals / Wildcard Bypass | attack | [c952_ssh_ca_missing_principals_wildcard_bypass.py](../../../../challenges/c952_ssh_ca_missing_principals_wildcard_bypass.py) |
| `C953` | TEE Attestation TCB SVN Downgrade Attack | attack | [c953_tee_tcb_downgrade.py](../../../../challenges/c953_tee_tcb_downgrade.py) |
| `C954` | MLS (RFC 9420) Epoch Fork Race Attack | attack | [c954_mls_epoch_fork_race.py](../../../../challenges/c954_mls_epoch_fork_race.py) |
| `C955` | PQ3 Hybrid Ratchet Epoch-Desync Key-Derivation Attack | attack | [c955_pq3_ratchet_desync_guard.py](../../../../challenges/c955_pq3_ratchet_desync_guard.py) |
| `C956` | TLS 1.3 ECH retry_configs Authentication Guard | attack | [c956_tls_ech_retry_configs_guard.py](../../../../challenges/c956_tls_ech_retry_configs_guard.py) |
| `C957` | QUIC 0-RTT Anti-Replay Strike-Register Guard | attack | [c957_quic_0rtt_anti_replay_strike_guard.py](../../../../challenges/c957_quic_0rtt_anti_replay_strike_guard.py) |
| `C958` | MLS External Proposal Authorization Guard | attack | [c958_mls_external_proposal_auth_guard.py](../../../../challenges/c958_mls_external_proposal_auth_guard.py) |
| `C959` | Megolm Ratchet Forward-Secrecy Guard | attack | [c959_megolm_ratchet_forward_secrecy_guard.py](../../../../challenges/c959_megolm_ratchet_forward_secrecy_guard.py) |
| `C960` | OpenSSH KRL Revoked-Serial Check Guard | attack | [c960_ssh_krl_revoked_serial_guard.py](../../../../challenges/c960_ssh_krl_revoked_serial_guard.py) |
| `C961` | Signal Double Ratchet MAX_SKIP DoS Guard | attack | [c961_double_ratchet_max_skip_dos.py](../../../../challenges/c961_double_ratchet_max_skip_dos.py) |
| `C962` | RPKI ROA Loose maxLength Sub-Prefix Hijack | attack | [c962_rpki_roa_maxlength_hijack.py](../../../../challenges/c962_rpki_roa_maxlength_hijack.py) |
| `C963` | QUIC (RFC 9000) Pre-Validation 3x Amplification Guard | attack | [c963_quic_address_amplification.py](../../../../challenges/c963_quic_address_amplification.py) |
| `C964` | STARTTLS Plaintext Buffer-Injection Attack | attack | [c964_starttls_buffer_injection.py](../../../../challenges/c964_starttls_buffer_injection.py) |
| `C965` | SSH Terrapin (CVE-2023-48795) Prefix-Truncation Attack | attack | [c965_ssh_terrapin_prefix_truncation.py](../../../../challenges/c965_ssh_terrapin_prefix_truncation.py) |
| `C966` | QUIC Version-Negotiation Downgrade Attack (RFC 9368) | attack | [c966_quic_version_negotiation_downgrade.py](../../../../challenges/c966_quic_version_negotiation_downgrade.py) |
| `C1030` | SRP-6a Zero-Key (A mod N == 0) Authentication Bypass | attack | [c1030_srp_zero_key_bypass.py](../../../../challenges/c1030_srp_zero_key_bypass.py) |
| `C1031` | WireGuard Under-Load Cookie (mac2) Spoofing / DoS Attack | attack | [c1031_wireguard_cookie_mac2_dos.py](../../../../challenges/c1031_wireguard_cookie_mac2_dos.py) |
| `C1033` | MACsec Packet Number (PN) Exhaustion / Wraparound Nonce Reuse Attack | attack | [c1033_macsec_pn_exhaustion_rotation.py](../../../../challenges/c1033_macsec_pn_exhaustion_rotation.py) |

## medium (53)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C967` | SSH Terrapin CVE-2023-48795 strict-kex Guard | attack | [c967_ssh_terrapin_cve_2023_48795.py](../../../../challenges/c967_ssh_terrapin_cve_2023_48795.py) |
| `C968` | CRIME / BREACH Compression-Oracle Secret Extraction | attack | [c968_crime_breach_compression_oracle.py](../../../../challenges/c968_crime_breach_compression_oracle.py) |
| `C969` | Reflection Attack Missing Role/Direction Separation | attack | [c969_reflection_attack_role_sep.py](../../../../challenges/c969_reflection_attack_role_sep.py) |
| `C970` | QUIC Retry Token Client-IP Binding Bypass | attack | [c970_quic_retry_token_forgery.py](../../../../challenges/c970_quic_retry_token_forgery.py) |
| `C971` | MLS TreeKEM confirmation_tag Fork Detection | attack | [c971_mls_treekem_confirmation_fork.py](../../../../challenges/c971_mls_treekem_confirmation_fork.py) |
| `C972` | TLS 1.3 KeyUpdate Sequence-Number Reset Nonce Reuse | attack | [c972_tls13_keyupdate_seq_reset.py](../../../../challenges/c972_tls13_keyupdate_seq_reset.py) |
| `C973` | TLS 1.2 Triple Handshake Missing Extended Master Secret (RFC 7627) | attack | [c973_tls12_triple_handshake_ems.py](../../../../challenges/c973_tls12_triple_handshake_ems.py) |
| `C974` | LWR (Learning With Rounding) Small-Modulus Noise Recovery | attack | [c974_lwr_rounding_noise_recovery.py](../../../../challenges/c974_lwr_rounding_noise_recovery.py) |
| `C975` | TLS X.509 Wildcard Matching (RFC 6125) Multi-Label Bypass | attack | [c975_tls_wildcard_rfc6125.py](../../../../challenges/c975_tls_wildcard_rfc6125.py) |
| `C976` | TLS Static STEK (Session Ticket Encryption Key) Forward-Secrecy Break | attack | [c976_tls_static_stekey_fs_break.py](../../../../challenges/c976_tls_static_stekey_fs_break.py) |
| `C977` | Cached Ephemeral DH Key Compromise Attack | attack | [c977_cached_ephemeral_dh_leak.py](../../../../challenges/c977_cached_ephemeral_dh_leak.py) |
| `C978` | Noise Protocol Rekey Nonce Wraparound AEAD Reuse Attack | attack | [c978_noise_protocol_rekey_nonce_wraparound.py](../../../../challenges/c978_noise_protocol_rekey_nonce_wraparound.py) |
| `C979` | MLS TreeKEM Stale Leaf-Key Reuse Guard | attack | [c979_mls_treekem_stale_leaf_key_reuse.py](../../../../challenges/c979_mls_treekem_stale_leaf_key_reuse.py) |
| `C980` | HPKE Export Empty-Context Cross-Protocol Collision | attack | [c980_hpke_export_empty_context_cross_protocol.py](../../../../challenges/c980_hpke_export_empty_context_cross_protocol.py) |
| `C981` | SSH Terrapin Prefix Truncation (CVE-2023-48795) | attack | [c981_ssh_terrapin_prefix_truncation_cve_2023_48795.py](../../../../challenges/c981_ssh_terrapin_prefix_truncation_cve_2023_48795.py) |
| `C982` | SPAKE2 (RFC 9382) Missing Identity Transcript UKS Attack | attack | [c982_spake2_missing_identity_transcript_ukc.py](../../../../challenges/c982_spake2_missing_identity_transcript_ukc.py) |
| `C983` | Double Ratchet Skipped-Key DoS Guard | attack | [c983_double_ratchet_skipped_key_dos.py](../../../../challenges/c983_double_ratchet_skipped_key_dos.py) |
| `C984` | OAuth 2.0 PKCE Downgrade Bypass (RFC 7636) | attack | [c984_oauth2_pkce_downgrade_bypass.py](../../../../challenges/c984_oauth2_pkce_downgrade_bypass.py) |
| `C985` | CRIME / BREACH Compression-Oracle Secret Recovery | attack | [c985_crime_breach_compression_oracle_secret_recovery.py](../../../../challenges/c985_crime_breach_compression_oracle_secret_recovery.py) |
| `C986` | Post-Quantum Hybrid Combiner Downgrade Attack | attack | [c986_post_quantum_hybrid_combiner_downgrade.py](../../../../challenges/c986_post_quantum_hybrid_combiner_downgrade.py) |
| `C987` | TLS 1.3 0-RTT Anti-Replay Strike-Register Cache | attack | [c987_tls13_0rtt_replay_anti_replay_cache.py](../../../../challenges/c987_tls13_0rtt_replay_anti_replay_cache.py) |
| `C988` | QUIC Initial Packet 3x Amplification Cap (RFC 9000) | attack | [c988_quic_initial_packet_amplification_3x_cap.py](../../../../challenges/c988_quic_initial_packet_amplification_3x_cap.py) |
| `C989` | HTTP/3 QPACK Dynamic-Table Compression BREACH Side-Channel | attack | [c989_http3_qpack_compression_breach_sidechannel.py](../../../../challenges/c989_http3_qpack_compression_breach_sidechannel.py) |
| `C990` | gRPC mTLS Missing SAN URI (SPIFFE ID) Verification | attack | [c990_grpc_mtls_missing_san_uri_verification.py](../../../../challenges/c990_grpc_mtls_missing_san_uri_verification.py) |
| `C991` | X.509 CRL Missing crlNumber Monotonicity Rollback Attack | attack | [c991_crl_missing_crl_number_rollback.py](../../../../challenges/c991_crl_missing_crl_number_rollback.py) |
| `C992` | IPsec IKEv2 AUTH_NULL (RFC 7619) Downgrade Attack | attack | [c992_ipsec_ikev2_null_auth_downgrade.py](../../../../challenges/c992_ipsec_ikev2_null_auth_downgrade.py) |
| `C993` | BGPsec / RPKI ROA Loose maxLength Sub-Prefix Hijack | attack | [c993_bgpsec_rpki_roa_missing_maxlength.py](../../../../challenges/c993_bgpsec_rpki_roa_missing_maxlength.py) |
| `C994` | ASN.1 BER vs Strict DER Signature Malleability | attack | [c994_asn1_ber_vs_der_signature_malleability.py](../../../../challenges/c994_asn1_ber_vs_der_signature_malleability.py) |
| `C995` | E2EE MLS TreeKEM Blank-Node Epoch Fork | attack | [c995_e2ee_mls_treekem_blank_node_epoch_fork.py](../../../../challenges/c995_e2ee_mls_treekem_blank_node_epoch_fork.py) |
| `C996` | OAuth 2.0 PKCE Downgrade (`plain` / Omitted `code_verifier`) Bypass | model | [c996_auth_oauth2_pkce_downgrade_plain_bypass.py](../../../../challenges/c996_auth_oauth2_pkce_downgrade_plain_bypass.py) |
| `C997` | Augmented PAKE (OPAQUE) Account-Enumeration Error Oracle | model | [c997_auth_opaque_pake_error_oracle_enumeration.py](../../../../challenges/c997_auth_opaque_pake_error_oracle_enumeration.py) |
| `C998` | OAuth 2.0 PKCE S256 code_challenge verification and replay guard. | model | [c998_oauth_pkce_downgrade_replay_guard.py](../../../../challenges/c998_oauth_pkce_downgrade_replay_guard.py) |
| `C999` | TLS 1.3 0-RTT session ticket AEAD decryption and single-use replay guard. | model | [c999_tls_0rtt_session_ticket_replay_guard.py](../../../../challenges/c999_tls_0rtt_session_ticket_replay_guard.py) |
| `C1000` | MLS TreeKEM unmerged-leaf epoch transcript desync attack. | attack | [c1000_mls_treekem_unmerged_leaf_desync_attack.py](../../../../challenges/c1000_mls_treekem_unmerged_leaf_desync_attack.py) |
| `C1001` | Noise Protocol prologue bypass MITM attack. | attack | [c1001_noise_prologue_bypass_mitm_attack.py](../../../../challenges/c1001_noise_prologue_bypass_mitm_attack.py) |
| `C1002` | Fiat-Shamir weak transcript grinding attack. | attack | [c1002_fiat_shamir_transcript_grinding_attack.py](../../../../challenges/c1002_fiat_shamir_transcript_grinding_attack.py) |
| `C1003` | CRIME/BREACH HTTP compression-length oracle attack. | attack | [c1003_crime_breach_compression_oracle_attack.py](../../../../challenges/c1003_crime_breach_compression_oracle_attack.py) |
| `C1004` | BLE KNOB (Key Negotiation of Bluetooth) entropy downgrade attack. | attack | [c1004_ble_knob_entropy_downgrade_attack.py](../../../../challenges/c1004_ble_knob_entropy_downgrade_attack.py) |
| `C1005` | 5G SUCI null-scheme downgrade attack vs ECIES Profile A guard. | attack | [c1005_5g_suci_null_scheme_downgrade_attack.py](../../../../challenges/c1005_5g_suci_null_scheme_downgrade_attack.py) |
| `C1006` | EMV Unpredictable Number (UN) replay vs CSPRNG UN guard. | attack | [c1006_emv_unpredictable_number_replay_attack.py](../../../../challenges/c1006_emv_unpredictable_number_replay_attack.py) |
| `C1007` | SPDM VCA transcript downgrade attack vs Ed25519 transcript binding. | attack | [c1007_spdm_vca_transcript_downgrade_attack.py](../../../../challenges/c1007_spdm_vca_transcript_downgrade_attack.py) |
| `C1008` | TLS 1.3 PSK binder truncation/mismatch attack + RFC 8448 key schedule. | attack | [c1008_tls13_psk_binder_truncation_attack.py](../../../../challenges/c1008_tls13_psk_binder_truncation_attack.py) |
| `C1009` | Noise IK Key Compromise Impersonation (KCI) vs X25519 ss-binding. | attack | [c1009_noise_ik_kci_static_compromise_attack.py](../../../../challenges/c1009_noise_ik_kci_static_compromise_attack.py) |
| `C1020` | QUIC Retry Token Forgery / Replay Attack | attack | [c1020_quic_retry_token_forgery.py](../../../../challenges/c1020_quic_retry_token_forgery.py) |
| `C1021` | QUIC Version Negotiation Downgrade Attack | attack | [c1021_quic_version_negotiation_downgrade.py](../../../../challenges/c1021_quic_version_negotiation_downgrade.py) |
| `C1023` | Signal PQXDH One-Time Prekey (OPK) Replay Attack | attack | [c1023_signal_pqxdh_opk_replay.py](../../../../challenges/c1023_signal_pqxdh_opk_replay.py) |
| `C1025` | Double Ratchet Skipped-Key Cache Exhaustion (DoS) Attack | attack | [c1025_double_ratchet_skipped_key_dos.py](../../../../challenges/c1025_double_ratchet_skipped_key_dos.py) |
| `C1026` | HPKE Exporter Context Domain-Separation Collision Attack | attack | [c1026_hpke_export_context_collision.py](../../../../challenges/c1026_hpke_export_context_collision.py) |
| `C1027` | HPKE Sequence-Number Nonce Reuse Attack | attack | [c1027_hpke_nonce_reuse_export.py](../../../../challenges/c1027_hpke_nonce_reuse_export.py) |
| `C1028` | OPAQUE PAKE Weak-KDF Offline Dictionary Attack | attack | [c1028_opaque_pake_offline_dictionary.py](../../../../challenges/c1028_opaque_pake_offline_dictionary.py) |
| `C1029` | SPAKE2 Identity-Omitted Transcript Unknown Key-Share (UKS) Attack | attack | [c1029_spake2_identity_transcript_ukc.py](../../../../challenges/c1029_spake2_identity_transcript_ukc.py) |
| `C1032` | IPsec IKEv2 AUTH_NULL Downgrade Attack | attack | [c1032_ipsec_ikev2_null_auth_downgrade.py](../../../../challenges/c1032_ipsec_ikev2_null_auth_downgrade.py) |
| `C1034` | OpenPGP CFB Malleability / Missing MDC (Efail) Attack | attack | [c1034_pgp_cfb_malleability_exfil.py](../../../../challenges/c1034_pgp_cfb_malleability_exfil.py) |

## hard (10)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1010` | HPKE (X25519 + HKDF-SHA256 + AES-256-GCM) Context Binding | attack | [c1010_hpke_context_binding.py](../../../../challenges/c1010_hpke_context_binding.py) |
| `C1011` | SRP-6a Zero-Client-Key (A = 0 mod N) Login Bypass (Cryptopals #37) | attack | [c1011_srp_zero_key_bypass.py](../../../../challenges/c1011_srp_zero_key_bypass.py) |
| `C1012` | Unauthenticated Diffie-Hellman Active MITM Attack | attack | [c1012_dh_unauthenticated_mitm.py](../../../../challenges/c1012_dh_unauthenticated_mitm.py) |
| `C1013` | Signal Double Ratchet — Skipped-Message Key Exhaustion & Replay Desync | attack | [c1013_double_ratchet_skip_replay.py](../../../../challenges/c1013_double_ratchet_skip_replay.py) |
| `C1014` | Static-Static DH Key-Compromise Impersonation (KCI) vs. Noise IK / WireGuard | attack | [c1014_noise_kci_impersonation.py](../../../../challenges/c1014_noise_kci_impersonation.py) |
| `C1015` | TLS 1.3 0-RTT Early-Data Replay Attack vs. Anti-Replay Strike Register | attack | [c1015_tls13_0rtt_early_data_replay.py](../../../../challenges/c1015_tls13_0rtt_early_data_replay.py) |
| `C1016` | WireGuard-Style DoS Cookie Reply Missing `mac1` / Stateless Cookie | attack | [c1016_wireguard_cookie_reply_mac1_dos_bypass.py](../../../../challenges/c1016_wireguard_cookie_reply_mac1_dos_bypass.py) |
| `C1018` | TLS 1.3 0-RTT Early Data Replay Attack | attack | [c1018_tls13_early_data_replay.py](../../../../challenges/c1018_tls13_early_data_replay.py) |
| `C1022` | Noise Protocol Key-Compromise Impersonation (KCI) Attack | attack | [c1022_noise_kci_static_compromise.py](../../../../challenges/c1022_noise_kci_static_compromise.py) |
| `C1024` | MLS TreeKEM Epoch Fork / Confirmation Tag Attack | attack | [c1024_mls_treekem_epoch_fork.py](../../../../challenges/c1024_mls_treekem_epoch_fork.py) |

## advanced (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1017` | TLS 1.3 PSK Binder Truncation / Modification Attack | attack | [c1017_tls13_psk_binder_truncation.py](../../../../challenges/c1017_tls13_psk_binder_truncation.py) |
| `C1019` | SSH Prefix Truncation (Terrapin / CVE-2023-48795) Attack | attack | [c1019_ssh_prefix_truncation_terrapin.py](../../../../challenges/c1019_ssh_prefix_truncation_terrapin.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
