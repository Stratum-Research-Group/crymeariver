# Next-Generation Attack Paths (`C701`–`C750`)

This document maps multi-layer cryptographic, ZK, MPC/FHE, hardware, and protocol/agentic attack reproductions (`4` `KIND = "attack"` scripts: `C701`, `C702`, `C741`, `C742`) and conformance/invariant models (`46` `KIND = "model"` scripts) in `C701`–`C750`.

## 1. Cross-Layer Crypto-to-Parser & Protocol Binding (`C707`, `C711`, `C712`, `C715`, `C746`, `C749`)
- **Pattern:** Non-canonical CBOR/XML/JWS encoding or omitted token binding → algorithm/identity confusion → replay or privilege escalation.
- **Models & RFC Vectors:**
  - `C707`: W3C WebAuthn 37-byte binary `authenticatorData` + P-256 ECDSA assertion verification (`UV` bit & `rpIdHash` guard).
  - `C711`: Official RFC 9449 Fig. 2 DPoP ES256 proof JWT + Sec. 6.1 RFC 7638 `jkt` thumbprint & `jti` replay guard.
  - `C712`: Official RFC 9052 Appendix C.2.1 `COSE_Sign1` binary CBOR vector + RFC 8949 duplicate map-key rejection (`ES256` → `HS256` downgrade guard).
  - `C715`: Official RFC 9180 Appendix A.1.1 HPKE `AES-128-GCM` sequence-number encryption vectors (`seq` 0, 1, 2, 4, 255) + overflow guard.
  - `C746`: Official OpenID Connect Core 1.0 Appendix A.1 `at_hash` vector + token-substitution guard.
  - `C749`: SAML 2.0 CVE-2017-11427 XML comment-splitting DOM differential (`minidom` `firstChild` vs canonical `ElementTree`).

## 2. Quantum-Classical Hybrid & Lattice Timing (`C701`, `C705`, `C710`, `C718`, `C719`)
- **Full-Crypto Attack (`C701`):** 5-seed Welch *t*-test timing attack on early-abort ML-KEM-768 Fujisaki–Okamoto decapsulation (`|t| > 4.5`) vs constant-time FIPS 203 `ML_KEM_768.decaps` (`|t| < 4.5`).
- **Conformance & Sampler Models:** NIST ACVP FIPS 204 ML-DSA-44/65/87 `keyGen` + sign/verify (`C710`, `c710_dilithium_acvp_keygen_conformance.py`), exact 18-entry 72-bit Falcon `sign.c` RCDT early-exit vs 18-step borrow scan (`C718`), FrodoKEM 8-bit-flip FO rejection (`C719`), and hybrid `X25519MLKEM768` policy enforcement (`C705`).

## 3. ZK Proof-System Soundness & Transcript Binding (`C703`, `C709`, `C714`, `C725`–`C732`)
- **Models:** PlonK lookup selector booleanity (`C703`), Fiat–Shamir public-input binding (`C709`), KZG SRS powers-of-tau consistency (`C714`), Nova IVC cross-term binding (`C725`), PlonK grand-product boundaries (`C726`), ethSTARK/FRI conjectured soundness bits (`C727`: 106b secure vs 30b under-queried), and non-native limb/alias checks (`C731`, `C732`).

## 4. Threshold, Side-Channel & Hardware Fault Attacks (`C702`, `C741`, `C742`)
- **FROST VM-Rollback Nonce Reuse (`C702`, `KIND = "attack"`):** Reproduces official RFC 9591 Appendix E.5 `FROST(secp256k1, SHA-256)` test vectors (`expand_message_xmd` `H1`/`H2` + Appendix B `prime_order_verify`), then recovers participant secret shares over 5 seeds by solving the $3 \times 3$ linear system across 3 nonce-reused sessions vs fresh-nonce negative control.
- **ECC EM Template Attack (`C741`, `KIND = "attack"`):** Profiles 16-class (4-bit window) multivariate Gaussian templates and classifies 200 unseen `SECP256K1` scalars per seed across 5 seeds (~80% unblinded accuracy vs ~6.25% $1/16$ uniform chance under Coron $k + r \cdot n$ scalar blinding).
- **RSA-2048 CRT Bellcore Fault (`C742`, `KIND = "attack"`):** Verifies published RFC 7517 Appendix A.2 RSA-2048 CRT key + single-fault Bellcore prime recovery and factors 5/5 seeded RSA-2048 keys vs verify-after-sign suppression.
