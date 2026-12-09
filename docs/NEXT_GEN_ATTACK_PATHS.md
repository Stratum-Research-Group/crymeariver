# Next-Generation Attack Paths (`C701`–`C750`)

This document maps emerging multi-layer cryptographic, ZK, MPC/FHE, hardware, and protocol/agentic attack paths to reproducible Crymeariver challenges and models (`C701`–`C750`).

## 1. Cross-Layer Crypto-to-Parser Chains
- **Pattern:** Non-canonical CBOR/ASN.1/JSON encoding → signature/MAC algorithm confusion → privilege escalation.
- **Mitigations:** Constant-time tag verification (`hmac.compare_digest`), canonical encoding checks, and strict `crit`/protected-header enforcement.

## 2. Quantum-Classical Hybrid Downgrade (`C701`, `C705`)
- **Pattern:** Stripping `X25519MLKEM768` key shares in `ClientHello` / `HelloRetryRequest` to force classical-only ECDHE (Harvest-Now-Decrypt-Later), or exploiting non-constant-time Fujisaki–Okamoto implicit rejection during ML-KEM decapsulation.
- **Mitigations:** Policy-enforced hybrid key-share requirements (`C705`) and branchless `hmac.compare_digest` + full-work decapsulation (`C701`).

## 3. ZK Proof-System-to-Bridge Chains (`C703`)
- **Pattern:** Unconstrained selector or lookup-table boundary in PlonK/Halo2 custom gates → forged state-root proof → unauthorized bridge withdrawal.
- **Mitigations:** Booleanity constraints on selectors (`s * (s - 1) === 0`) and strict table-membership checks on active rows (`C703`).

## 4. TEE, Threshold, FHE & Agentic Identity Chains (`C702`, `C704`, `C706`, `C707`, `C708`)
- **FROST Nonce Reuse (`C702`):** Reusing a signing commitment across two threshold sessions leaks the group secret.
- **TEE TCB Downgrade (`C704`):** Accepting stale TCB SVN or unbound `report_data` allows enclave quote replay.
- **FHE `IND-CPA^D` (`C706`):** Undersized smudging noise leaks secret-key bits from decryption errors.
- **WebAuthn `uv` / `rpId` (`C707`) & MCP Token Replay (`C708`):** Missing `uv=1`, relaxed `rpIdHash` matching, or missing `aud`/`jti` binding enables cross-origin/cross-tool replay.
