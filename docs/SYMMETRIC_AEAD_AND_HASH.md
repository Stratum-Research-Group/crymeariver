# Symmetric Ciphers, AEAD Modes & Hash Functions Deep Dive

> **Scope:** Block-cipher mode malleability, nonce-reuse catastrophies, stream-cipher biases, hash length-extension, herding, and MAC truncation across `crymeariver` (`C1`–`C650`).

---

## 1. AEAD & Block-Cipher Mode Failures
- **AES-GCM Nonce Reuse — Forbidden Attack (`C17`):** Reusing a 96-bit nonce under the same AES-GCM key leaks $P_1 \oplus P_2 = C_1 \oplus C_2$ and yields a polynomial equation over $\mathrm{GF}(2^{128})$ that recovers the GHASH authentication key $H$, enabling arbitrary tag forgery. Fix: unique nonces per encryption (or AES-GCM-SIV / XChaCha20-Poly1305).
- **AES-GCM-SIV POLYVAL Reuse (`C396`):** Deterministic nonce-misuse-resistant AEAD still leaks plaintext equality when $(N, P)$ repeats. Fix: fresh random nonces.
- **AES-CBC Padding Oracle (`C18`), Bit-Flipping (`C35`) & CBC-R Forgery (`C279`):** Unauthenticated CBC allows byte-by-byte plaintext recovery via PKCS#7 padding errors (`C18`), controlled plaintext flipping via IV/previous-block XOR (`C35`), and arbitrary chosen-plaintext forgery (`C279`). Fix: Encrypt-then-MAC or AEAD (AES-GCM / ChaCha20-Poly1305).
- **AES-ECB Cookie Block Splicing (`C376`):** Stateless 16-byte ECB blocks can be cut-and-pasted across cookies to splice `role=admin`. Fix: AEAD.
- **AES-XTS Sector Swap (`C351`) & AEAD Stream Reorder (`C319`):** Disk-encryption XTS lacks authentication across identical tweaks; chunked AEAD streams without `(chunk_index, is_final)` in AAD allow chunk reordering and truncation.

---

## 2. Stream Ciphers, LFSRs & PRNGs
- **RC4 Weak-IV FMS Bias (`C217`) & Second-Byte Bias (`C147`):** Exploits RC4 KSA/PRGA statistical biases to recover secret key bytes vs. ChaCha20 negative control.
- **Berlekamp–Massey LFSR Keystream Recovery (`C478`):** Recovers the minimal feedback polynomial of an $L$-bit LFSR from just $2L$ keystream bits.
- **MT19937 State Cloning (`C21`):** Observing 624 consecutive 32-bit outputs inverts tempering and predicts 100% of future outputs. Fix: OS CSPRNG (`secrets` / `getrandom()`).

---

## 3. Hash Functions & MACs
- **SHA-256 Length-Extension (`C22`):** Merkle–Damgård `H(key || msg)` allows appending arbitrary data without knowing `key`. Fix: HMAC-SHA256 or SHA-3/BLAKE3.
- **Merkle–Damgård Herding / Nostradamus Attack (`C487`):** Precomputed diamond collision structure lets an attacker commit to a hash before choosing a message prefix. Fix: SHA-3 / BLAKE2b / randomized hashing.
- **8-Bit Truncated MAC Online Forgery (`C515`):** Truncating HMAC to 1 byte allows forging arbitrary messages in $\le 256$ online queries. Fix: $\ge 128$-bit tags compared in constant time (`C43`).

---

## 4. Reproducible Commands

```bash
python3 challenges/c17_aes_gcm_nonce_reuse.py
python3 challenges/c18_aes_cbc_padding_oracle.py
python3 challenges/c22_sha256_length_extension.py
python3 challenges/c217_rc4_weak_iv_fms_bias.py
python3 challenges/c478_berlekamp_massey_lfsr_keystream_recovery.py
python3 challenges/c641_chain_classic_aead_mac_collapse.py
```
