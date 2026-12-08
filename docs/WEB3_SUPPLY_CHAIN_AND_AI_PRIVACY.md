# Web3 Smart Contracts, Software Supply Chain & AI Privacy Deep Dive

> **Scope:** EVM signature/permit/replay bugs, Sigstore/TUF supply-chain verification, Differential Privacy floating-point leakage, Federated Learning gradient inversion, and commit-reveal randomness beacons across `crymeariver` (`C1`–`C650`).

---

## 1. Web3 & Smart-Contract Cryptography (`C559`–`C561`, `C568`, `C570`)
- **Ethereum `ecrecover` Zero-Address Bypass (`C559`):** On malformed signatures, `ecrecover` returns `0x0`; comparing against an uninitialized `owner == address(0)` grants unauthorized access. Fix: `require(recovered != address(0))`.
- **EIP-712 Missing `chainId` (`C560`) & ERC-2612 Permit Replay (`C561`):** Omitting `chainId` from the EIP-712 domain separator enables cross-chain replay; omitting nonce increments allows infinite allowance replay. Fix: bind `(chainId, verifyingContract, nonce++)`.

---

## 2. Software Supply-Chain Security (`C540`–`C542`)
- **Sigstore Fulcio / Rekor Missing Inclusion Proof (`C540`):** Accepting short-lived Fulcio certificates without verifying a Rekor transparency-log inclusion proof allows silent backdoored artifact signing.
- **TUF Freeze (`C541`) & Mix-and-Match (`C542`):** Skipping `timestamp.json` expiration lets an attacker serve stale vulnerable packages indefinitely; skipping `snapshot.json` version consistency lets an attacker mix incompatible target metadata.

---

## 3. Privacy-Preserving AI & Decentralized Randomness (`C582`, `C583`, `C592`, `C594`)
- **Mironov Differential Privacy Float-Snap Leak (`C582`):** Naive IEEE-754 floating-point Laplace noise leaves predictable LSB bit-patterns that break $\epsilon$-DP guarantees. Fix: discrete Laplace or Mironov's snapping mechanism.
- **Federated Learning DLG Gradient Inversion (`C583`):** Sharing raw single-sample gradients $\nabla_w \mathcal{L}$ lets an honest-but-curious server algebraically invert private training data. Fix: secure aggregation + DP gradient clipping/noise.
- **Commit-Reveal Front-Running (`C592`) & Beacon Last-Revealer Bias (`C594`):** Low-entropy commits without salt are brute-forced in the mempool; the last revealer in a commit-reveal beacon can abort to bias the output by 1 bit. Fix: high-entropy salted commits + threshold VRF / VDF.

---

## 4. Reproducible Commands

```bash
python3 challenges/c540_sigstore_fulcio_rekor_missing_inclusion.py
python3 challenges/c559_ethereum_ecrecover_zero_address_bypass.py
python3 challenges/c582_differential_privacy_laplace_float_snap.py
python3 challenges/c583_federated_learning_gradient_inversion_dlg.py
python3 challenges/c647_chain_supply_chain_sigstore_tuf_takeover.py
python3 challenges/c649_chain_web3_ecrecover_permit_groth16_exploit.py
python3 challenges/c650_chain_ai_dp_mpc_beacon_manipulation.py
```
