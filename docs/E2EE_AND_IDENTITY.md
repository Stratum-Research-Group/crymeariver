# Modern E2EE Messaging, Identity & Real-World Parsing Deep Dive

> **Scope:** MLS (RFC 9420), PQXDH / X-Wing hybrid KEM combiners, WebAuthn/FIDO2, OAuth 2.0 PKCE, OPAQUE PAKE, ASN.1 BER/DER, X.509 Name Constraints, OpenPGP EFAIL, Dual_EC_DRBG, and PKCS#11 HSMs across `crymeariver` (`C1`–`C650`).

---

## 1. End-to-End Encrypted Messaging (`C449`, `C626`, `C627`)
- **MLS TreeKEM Epoch-Forking (`C626`):** Deriving epoch secrets without binding `GroupContext` (`group_id`, `epoch`, `tree_hash`, `confirmed_transcript_hash`) allows a malicious Delivery Service to fork a group with a hidden eavesdropper leaf while honest members derive identical epoch keys. Fix: RFC 9420 full `GroupContext` HKDF binding.
- **PQXDH / Hybrid KEM Combiner IND-CCA2 (`C627`):** Naive `H(ss_ecdh || ss_mlkem)` without ciphertext/PK binding fails IND-CCA2 when one component ciphertext is malleable. Fix: X-Wing combiner `H(ss1 || ss2 || ct1 || ct2 || pk)`.
- **Double Ratchet Skipped-Key DoS (`C449`):** Unbounded skipped-message key caches allow memory exhaustion via forged high sequence numbers. Fix: enforce `MAX_SKIP` cap.

---

## 2. Authentication & Identity Protocols (`C511`, `C628`–`C630`)
- **WebAuthn / FIDO2 `rpIdHash` & `origin` Confusion (`C628`):** Verifying only signature + challenge without checking `authData[0:32] == SHA256(expected_rp_id)`, `clientData.origin`, and `UP` flag allows phishing-origin assertion replay.
- **OAuth 2.0 PKCE `plain` Downgrade (`C629`):** Accepting `code_challenge_method=plain` lets an attacker who intercepts the authorization request redeem the code directly. Fix: mandate `S256`.
- **OPAQUE PAKE Account Enumeration (`C630`):** Returning distinct `USER_NOT_FOUND` errors leaks valid usernames. Fix: return deterministic fake envelopes derived from a server-only seed.
- **JWT `kid` Path-Traversal Key Confusion (`C511`):** Unsanitized `kid: "../../dev/null"` forces HS256 verification with empty key `b""`. Fix: strict in-memory `kid` allowlist.

---

## 3. Parsing, PKI, Mail, RNG & HSM Engineering (`C611`–`C615`)
- **ASN.1 BER vs. DER Signature Malleability (`C611`):** Redundant leading `0x00` bytes in BER integers mutate signature hashes without failing lax parsers. Fix: strict BIP-66 canonical DER.
- **X.509 Name Constraints SAN/CN Bypass (`C612`):** Checking Name Constraints only against `CN` misses rogue `SAN` dNSNames. Fix: RFC 5280 §4.2.1.10 SAN-first validation.
- **OpenPGP EFAIL CFB Malleability (`C613`):** Unauthenticated CFB allows known-plaintext XOR injection of HTML exfiltration gadgets. Fix: mandatory AEAD or MDC verification.
- **Dual_EC_DRBG Backdoor (`C614`):** Kleptographic trapdoor $P = e \cdot Q$ recovers exact next state $s_{i+1}$ from a single output $r_0$. Fix: NIST SP 800-90A `CTR_DRBG` / `Hash_DRBG`.
- **PKCS#11 HSM `C_WrapKey` Oracle (`C615`):** `CKA_EXTRACTABLE=True` + untrusted `CKA_WRAP` key extracts `CKA_SENSITIVE` master keys. Fix: `CKA_EXTRACTABLE=False` or `CKA_WRAP_WITH_TRUSTED=True`.

---

## 4. Reproducible Commands

```bash
python3 challenges/c611_asn1_ber_vs_der_signature_malleability.py
python3 challenges/c612_x509_name_constraints_san_cn_bypass.py
python3 challenges/c613_openpgp_efail_cfb_malleability_gadget.py
python3 challenges/c614_dual_ec_drbg_backdoor_state_recovery.py
python3 challenges/c615_pkcs11_hsm_wrap_key_attribute_oracle.py
python3 challenges/c626_e2ee_mls_treekem_blank_node_epoch_fork.py
python3 challenges/c627_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py
python3 challenges/c628_auth_webauthn_fido2_rpid_origin_confusion.py
python3 challenges/c629_auth_oauth2_pkce_downgrade_plain_bypass.py
python3 challenges/c630_auth_opaque_pake_error_oracle_enumeration.py
```
