# Web3 Smart Contracts, Software Supply Chain & AI Privacy Deep Dive

> **Scope:** EVM signature/permit/replay bugs, Sigstore/TUF supply-chain verification, Differential Privacy floating-point leakage, Federated Learning gradient inversion, and commit-reveal randomness beacons across `crymeariver` (`C1`–`C650`).

---

## 1. Web3 & Smart-Contract Cryptography (`C559`–`C561`, `C545`, `C609`)
- **Ethereum `ecrecover` Zero-Address Bypass (`C872`):** On malformed signatures, `ecrecover` returns `0x0`; comparing against an uninitialized `owner == address(0)` grants unauthorized access. Fix: `require(recovered != address(0))`.
- **EIP-712 Missing `chainId` (`C1008`) & ERC-2612 Permit Replay (`C873`):** Omitting `chainId` from the EIP-712 domain separator enables cross-chain replay; omitting nonce increments allows infinite allowance replay. Fix: bind `(chainId, verifyingContract, nonce++)`.

---

## 2. Software Supply-Chain Security (`C540`–`C542`)
- **Sigstore Fulcio / Rekor Missing Inclusion Proof (`C1056`):** Accepting short-lived Fulcio certificates without verifying a Rekor transparency-log inclusion proof allows silent backdoored artifact signing.
- **TUF Freeze (`C1057`) & Mix-and-Match (`C1001`):** Skipping `timestamp.json` expiration lets an attacker serve stale vulnerable packages indefinitely; skipping `snapshot.json` version consistency lets an attacker mix incompatible target metadata.

---

## 3. Privacy-Preserving AI & Decentralized Randomness (`C31`, `C1009`, `C649`, `C651`)
- **Mironov Differential Privacy Float-Snap Leak (`C31`):** Naive IEEE-754 floating-point Laplace noise leaves predictable LSB bit-patterns that break $\epsilon$-DP guarantees. Fix: discrete Laplace or Mironov's snapping mechanism.
- **Federated Learning DLG Gradient Inversion (`C1009`):** Sharing raw single-sample gradients $\nabla_w \mathcal{L}$ lets an honest-but-curious server algebraically invert private training data. Fix: secure aggregation + DP gradient clipping/noise.
- **Commit-Reveal Front-Running (`C649`) & Beacon Last-Revealer Bias (`C651`):** Low-entropy commits without salt are brute-forced in the mempool; the last revealer in a commit-reveal beacon can abort to bias the output by 1 bit. Fix: high-entropy salted commits + threshold VRF / VDF.

---

## 4. Reproducible Commands

```bash
python3 challenges/c1366_sigstore_fulcio_rekor_missing_inclusion.py
python3 challenges/c1182_ethereum_ecrecover_zero_address_bypass.py
python3 challenges/c41_differential_privacy_laplace_float_snap.py
python3 challenges/c1319_federated_learning_gradient_inversion_dlg.py
python3 challenges/c1164_chain_supply_chain_sigstore_tuf_takeover.py
python3 challenges/c1166_chain_web3_ecrecover_permit_groth16_exploit.py
python3 challenges/c1167_chain_ai_dp_mpc_beacon_manipulation.py
```
