# Hardware, Silicon & Microarchitectural Side-Channel Deep Dive

> **Scope:** Fault injection (DFA, Ed25519 deterministic-nonce faults, Bellcore CRT), DVFS frequency throttling (Hertzbleed), masked hardware glitches, 1st/2nd-order CPA/PCA, cache-timing, Spectre-v1, and branchless C++20 CT-ASM verification across `crymeariver` (`C1`–`C650`).

---

## 1. Fault Injection Attacks

### 1.1 AES Differential Fault Analysis — Piret–Quisquater (`C823`)
- **Mechanism:** Injecting a single-byte fault $\Delta$ before the final AES SubBytes produces ciphertext pair $(c, c')$ satisfying $S^{-1}(c \oplus k) \oplus S^{-1}(c' \oplus k) = \Delta$. Using the FIPS-197 AES S-box, just **2 faults** collapse all 256 last-round key candidates to the unique true key byte `0xa7`.
- **Remediation:** Redundant computation or infection-based fault detection before releasing ciphertext.

### 1.2 Ed25519 Deterministic-Nonce Fault Attack — Romailler–Pelissier (`C824`)
- **Mechanism:** Because Ed25519 derives $r = H(\text{prefix} \parallel M)$ deterministically, a single glitch perturbing $h = H(R \parallel A \parallel M)$ to $h' \ne h$ while reusing $r$ yields $S - S' \equiv (h - h') a \pmod L$, immediately recovering the private scalar $a = (S - S')(h - h')^{-1} \bmod L$.
- **Remediation:** Mandatory verify-after-sign (`S * B == R + h * A`) before releasing signatures.

### 1.3 Bellcore RSA-CRT Fault (`C816`)
- **Mechanism:** A fault in one CRT branch ($s_p$ or $s_q$) yields $\gcd(s_{\text{fault}}^e - m, N) = p$ or $q$ in microseconds.
- **Remediation:** Verify $s^e \equiv m \pmod N$ before returning signature (verified in `C816` and `kernels_ctypes.rsa_crt_decrypt_verified`).

---

## 2. Power, EM, DVFS & Masked Circuit Side Channels

- **ASCAD 1st-Order CPA & 10-Component PCA (`C811`):** Confirms 1st-order Boolean masking defeats 1st-order CPA (`key_rank = 97/256`) and 1st-order PCA-template (`median_rank = 186.0/256` vs. shuffled `144.5/256`).
- **2nd-Order Centered-Product CPA (`C826`):** Multiplies mean-centered share leakages $(L_1 - \mu_1)(L_2 - \mu_2)$, breaking 1st-order Boolean masking (`r = 0.368` vs. 1st-order `r = 0.023`) and recovering `k = 0x5a`. Fix: 2nd-order (3-share) masking.
- **Masked B2A Glitch Probing (`C825`):** Combinational glitches recombining $(x_0, x_1)$ in the same clock cycle leak the secret `100/100` vs. `0/100` with a registered Domain-Oriented Masking (DOM) pipeline barrier.
- **Hertzbleed DVFS Frequency Throttling (`C799`):** Hamming-weight-dependent power draw throttles CPU frequency, leaking secrets via wall-clock timing even in constant-time code (`2509.4 ns` vs. `2841.0 ns`). Fix: dual-rail constant-HW encoding.

---

## 3. Software Constant-Time & Microarchitectural Defenses
- **28 Branchless C++20 Scalar Kernels (`crypto_kernels.cpp`):** Verified `0 jcc` via `python3 crymeariver_cli.py verify-ct-asm` + ASan/UBSan clean (`make test-sanitizers`) + `dudect` Welch's *t*-tests.
- **Timing & Speculative Execution:** Kocher ModExp (`C806`), HMAC timing (`C807`), AES T-table cache-timing (`C757`, `C798`), Spectre-v1 bounds-check bypass (`C1010`).

---

## 4. Reproducible Commands

```bash
python3 crymeariver_cli.py verify-ct-asm
make test-sanitizers
python3 challenges/c1129_hw_aes_dfa_piret_quisquater_last_round_fault.py
python3 challenges/c1130_hw_ed25519_deterministic_nonce_fault_recovery.py
python3 challenges/c1102_hw_hertzbleed_dvfs_frequency_throttling_leak.py
python3 challenges/c1131_hw_masked_b2a_glitch_probing_leak.py
python3 challenges/c1132_hw_second_order_cpa_masked_aes_sbox.py
```
