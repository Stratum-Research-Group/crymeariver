# Chapter 4 · `HSH` — Hash functions

**Volume I** · chapter 4 of 6 · block `HSH` · `C125`–`C180` · 56 items

Domain as the registry defines it: Hash functions.

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · [docs/SYMMETRIC_AEAD_AND_HASH.md](../../../../docs/SYMMETRIC_AEAD_AND_HASH.md)

Tiers present: easy 9 · medium 30 · hard 10 · advanced 5 · extra 2

Tiers absent: none

Kind: attack 36 · model 20

## easy (9)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C125` | Birthday Collision Attack on Truncated Hash (32-bit SHA-256 Prefix). | model | [c125_birthday_collision.py](../../../../challenges/c125_birthday_collision.py) |
| `C126` | SHAKE256 XOF Prefix-Collision vs Domain Separation | model | [c126_shake256_xof_domain_sep.py](../../../../challenges/c126_shake256_xof_domain_sep.py) |
| `C127` | FIPS 180-4 SHA-512/256 Distinct IVs vs Naive Truncated SHA-512 | model | [c127_sha512_256_distinct_iv.py](../../../../challenges/c127_sha512_256_distinct_iv.py) |
| `C128` | FIPS 202 SHA3-256 & SHAKE256 Official Empty-Input Vectors | model | [c128_fips202_sha3_shake256_conformance.py](../../../../challenges/c128_fips202_sha3_shake256_conformance.py) |
| `C129` | RFC 7693 BLAKE2b & BLAKE2s Official Vector Conformance | model | [c129_rfc7693_blake2b_blake2s_conformance.py](../../../../challenges/c129_rfc7693_blake2b_blake2s_conformance.py) |
| `C130` | C130 [MODEL]: SLH-DSA (FIPS 205) FORS Tree-Index Domain-Separation Guard. | model | [c130_slhdsa_fors_tree_collision_guard.py](../../../../challenges/c130_slhdsa_fors_tree_collision_guard.py) |
| `C173` | Blake3 Compression Differential (NHSH10) | attack | [c173_blake3_compression_differential.py](../../../../challenges/c173_blake3_compression_differential.py) |
| `C178` | Crc32 Linearity Signature Bypass (NHSH15) | attack | [c178_crc32_linearity_signature_bypass.py](../../../../challenges/c178_crc32_linearity_signature_bypass.py) |
| `C179` | Hash Dos Bucket Collision (NHSH16) | attack | [c179_hash_dos_bucket_collision.py](../../../../challenges/c179_hash_dos_bucket_collision.py) |

## medium (30)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C131` | Three Cryptanalytic Space Probes on SHA-1 (Differential, Algebraic, Grover). | model | [c131_sha1_space_probes.py](../../../../challenges/c131_sha1_space_probes.py) |
| `C132` | SHA-3 (Keccak Sponge) Length-Extension Immunity vs SHA-256. | attack | [c132_sha3_sponge_immunity.py](../../../../challenges/c132_sha3_sponge_immunity.py) |
| `C133` | RFC 6962 Domain-Separated Merkle Inclusion Proofs | model | [c133_merkle_inclusion_proof.py](../../../../challenges/c133_merkle_inclusion_proof.py) |
| `C134` | BLAKE2b Keyed MAC & Personalization Domain Separation | model | [c134_blake2b_keyed_mac.py](../../../../challenges/c134_blake2b_keyed_mac.py) |
| `C135` | HMAC-SHA3-256 Message Authentication & Tamper Rejection | model | [c135_hmac_sha3_256_integrity.py](../../../../challenges/c135_hmac_sha3_256_integrity.py) |
| `C136` | CBC-MAC Variable-Length Message Extension Forgery | attack | [c136_cbcmac_length_extension.py](../../../../challenges/c136_cbcmac_length_extension.py) |
| `C137` | Toy Merkle-Damgard Chosen-Prefix Collision Attack | attack | [c137_md_chosen_prefix_collision.py](../../../../challenges/c137_md_chosen_prefix_collision.py) |
| `C138` | Naive XOR-of-Block-Hashes MAC Forgery | attack | [c138_sha256_xor_mac_forgery.py](../../../../challenges/c138_sha256_xor_mac_forgery.py) |
| `C139` | SHA-256 Flat-Concatenation Multi-Field Hash Ambiguity | attack | [c139_sha256_concat_field_confusion.py](../../../../challenges/c139_sha256_concat_field_confusion.py) |
| `C140` | Random Nonce Birthday Collision Bound vs. Extended 192-Bit / Counter Nonces | model | [c140_nonce_birthday_collision_bound.py](../../../../challenges/c140_nonce_birthday_collision_bound.py) |
| `C141` | TLS / SSH Cipher-Suite Downgrade via Missing Handshake Transcript Hash | attack | [c141_handshake_transcript_downgrade.py](../../../../challenges/c141_handshake_transcript_downgrade.py) |
| `C142` | Post-Quantum Lattice SIS (Short Integer Solution) Collision on Small Modulus | model | [c142_lattice_sis_small_modulus_collision.py](../../../../challenges/c142_lattice_sis_small_modulus_collision.py) |
| `C143` | ZK-Friendly Sponge (Poseidon-Style) Capacity-Lane Overwrite Collision | model | [c143_poseidon_sponge_capacity_overwrite_collision.py](../../../../challenges/c143_poseidon_sponge_capacity_overwrite_collision.py) |
| `C144` | Kelsey-Kohno "Nostradamus / Herding" Attack — Predicting the Future with a Hash | model | [c144_merkle_damgard_herding_nostradamus.py](../../../../challenges/c144_merkle_damgard_herding_nostradamus.py) |
| `C145` | Polyglot Hash Collision — Two Opposite Payloads with the EXACT Same Digest | model | [c145_polyglot_collision_dual_execution_branch.py](../../../../challenges/c145_polyglot_collision_dual_execution_branch.py) |
| `C146` | Joux's Multicollision — 2^16 = 65,536 Colliding Messages for the Cost of 16 Collisions | model | [c146_joux_multicollision_2k_collisions_in_k_steps.py](../../../../challenges/c146_joux_multicollision_2k_collisions_in_k_steps.py) |
| `C147` | Wycheproof RSA-PSS SHA-256 Real-Library Conformance | model | [c147_wycheproof_rsa_pss_sha256_conformance.py](../../../../challenges/c147_wycheproof_rsa_pss_sha256_conformance.py) |
| `C148` | Wycheproof RSA-OAEP SHA-256 Real-Library Conformance | model | [c148_wycheproof_rsa_oaep_sha256_conformance.py](../../../../challenges/c148_wycheproof_rsa_oaep_sha256_conformance.py) |
| `C149` | EIP-712 domain separator with salt and cross-chain ECDSA verification. | model | [c149_eip712_salt_domain_collision_guard.py](../../../../challenges/c149_eip712_salt_domain_collision_guard.py) |
| `C150` | AES-GCM non-96-bit IV length policy and GHASH J0 guard. | attack | [c150_aes_gcm_non96_iv_collision_attack.py](../../../../challenges/c150_aes_gcm_non96_iv_collision_attack.py) |
| `C151` | Hash domain concatenation ambiguity (suffix-extension) attack. | attack | [c151_hash_domain_suffix_extension_attack.py](../../../../challenges/c151_hash_domain_suffix_extension_attack.py) |
| `C152` | EVM delegatecall proxy storage-slot collision attack. | attack | [c152_delegatecall_storage_collision_attack.py](../../../../challenges/c152_delegatecall_storage_collision_attack.py) |
| `C153` | CBC-MAC variable-length extension attack vs HMAC-SHA256. | attack | [c153_cbc_mac_variable_length_extension_attack.py](../../../../challenges/c153_cbc_mac_variable_length_extension_attack.py) |
| `C154` | BLAKE2s tree-hashing node_depth/node_offset confusion + RFC 7693 KAT. | attack | [c154_blake2s_tree_node_depth_confusion_attack.py](../../../../challenges/c154_blake2s_tree_node_depth_confusion_attack.py) |
| `C155` | HashDoS bucket collision attack vs keyed HMAC-SHA256 hashing. | attack | [c155_hashdos_bucket_collision_attack.py](../../../../challenges/c155_hashdos_bucket_collision_attack.py) |
| `C156` | SHA-256 Merkle tree second-preimage attack + RFC 6962 MTH. | attack | [c156_sha256_merkle_second_preimage_attack.py](../../../../challenges/c156_sha256_merkle_second_preimage_attack.py) |
| `C172` | Blake2B Boomerang Collision (NHSH09) | attack | [c172_blake2b_boomerang_collision.py](../../../../challenges/c172_blake2b_boomerang_collision.py) |
| `C176` | Whirlpool 5Round Rebound (NHSH13) | attack | [c176_whirlpool_5round_rebound.py](../../../../challenges/c176_whirlpool_5round_rebound.py) |
| `C177` | Merkle Hellman Commitment Ambiguity (NHSH14) | attack | [c177_merkle_hellman_commitment_ambiguity.py](../../../../challenges/c177_merkle_hellman_commitment_ambiguity.py) |
| `C180` | Multicollision Concatenated Hash (NHSH17) | attack | [c180_multicollision_concatenated_hash.py](../../../../challenges/c180_multicollision_concatenated_hash.py) |

## hard (10)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C157` | SHA-256 Hash Length-Extension Attack on H(key \\|\\| msg) (20 seeded trials). | attack | [c157_hash_length_extension.py](../../../../challenges/c157_hash_length_extension.py) |
| `C158` | Joux's Merkle-Damgard 2^k Multicollision Attack | attack | [c158_joux_multicollision.py](../../../../challenges/c158_joux_multicollision.py) |
| `C159` | CRC32 Linearity / Unkeyed Integrity Forgery | attack | [c159_crc32_linearity_forgery.py](../../../../challenges/c159_crc32_linearity_forgery.py) |
| `C160` | CRC-16/CCITT Linearity Forgery (Arbitrary Payload Patching) | attack | [c160_crc16_linearity_patch.py](../../../../challenges/c160_crc16_linearity_patch.py) |
| `C161` | Bitcoin Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459) | attack | [c161_merkle_tree_odd_leaf_duplication.py](../../../../challenges/c161_merkle_tree_odd_leaf_duplication.py) |
| `C162` | Frozen Heart — Fiat-Shamir Weak Transcript Forgery in Schnorr ZK Proofs | attack | [c162_frozen_heart_fiat_shamir.py](../../../../challenges/c162_frozen_heart_fiat_shamir.py) |
| `C167` | Md5 Chosen Prefix 48Round (NHSH04) | attack | [c167_md5_chosen_prefix_48round.py](../../../../challenges/c167_md5_chosen_prefix_48round.py) |
| `C168` | Ripemd160 36Round Collision (NHSH05) | attack | [c168_ripemd160_36round_collision.py](../../../../challenges/c168_ripemd160_36round_collision.py) |
| `C171` | Sha3 Zero Sum Distinguisher (NHSH08) | attack | [c171_sha3_zero_sum_distinguisher.py](../../../../challenges/c171_sha3_zero_sum_distinguisher.py) |
| `C175` | Groestl Rebound Collision (NHSH12) | attack | [c175_groestl_rebound_collision.py](../../../../challenges/c175_groestl_rebound_collision.py) |

## advanced (5)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C164` | Sha1 Shattered Verify And Extend (NHSH01) | attack | [c164_sha1_shattered_verify_and_extend.py](../../../../challenges/c164_sha1_shattered_verify_and_extend.py) |
| `C165` | Sha1 Chosen Prefix 40Round (NHSH02) | attack | [c165_sha1_chosen_prefix_40round.py](../../../../challenges/c165_sha1_chosen_prefix_40round.py) |
| `C166` | Md5 Wang Collision Full (NHSH03) | attack | [c166_md5_wang_collision_full.py](../../../../challenges/c166_md5_wang_collision_full.py) |
| `C169` | Sha256 40Round Chosen Prefix (NHSH06) | attack | [c169_sha256_40round_chosen_prefix.py](../../../../challenges/c169_sha256_40round_chosen_prefix.py) |
| `C174` | Ascon Hash 6Round Collision (NHSH11) | attack | [c174_ascon_hash_6round_collision.py](../../../../challenges/c174_ascon_hash_6round_collision.py) |

## extra (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C163` | Chosen-Prefix Certificate Collision with Predictable CA Serial Numbers | model | [c163_sha1_shambles_chosen_prefix_cert_collision.py](../../../../challenges/c163_sha1_shambles_chosen_prefix_cert_collision.py) |
| `C170` | Sha3 Keccak 6Round Collision (NHSH07) | attack | [c170_sha3_keccak_6round_collision.py](../../../../challenges/c170_sha3_keccak_6round_collision.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
