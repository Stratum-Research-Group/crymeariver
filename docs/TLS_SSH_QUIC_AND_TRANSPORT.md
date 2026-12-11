# TLS, SSH, QUIC, DTLS & Wireless Transport Security Deep Dive

> **Scope:** Cross-protocol RSA oracles (Bleichenbacher/DROWN), TLS 1.3 0-RTT replay, SSH Terrapin prefix truncation, QUIC/DTLS/HTTP3 DoS & compression oracles, and BLE/WPA2/WPA3/EMV protocol attacks across `crymeariver` (`C1`–`C650`).

---

## 1. TLS & SSH Handshake Attacks (`C310`, `C682`, `C274`, `C224`, `C702`)
- **Bleichenbacher & DROWN (`C310`, `C274`, `C224`):** Adaptive PKCS#1 v1.5 padding oracles narrow $[2B, 3B - 1]$ intervals to recover RSA session secrets; sharing an RSA key with SSLv2 enables cross-protocol DROWN decryption. Fix: TLS 1.3 ephemeral ECDHE + RSA-PSS/OAEP + implicit rejection.
- **TLS 1.3 0-RTT Early-Data Replay (`C702`):** Replaying 0-RTT `POST` requests duplicates non-idempotent state transitions. Fix: single-use ticket strike register and restricting 0-RTT to strictly idempotent requests.
- **SSH Terrapin — CVE-2023-48795 (`C682`):** Injecting `SSH_MSG_IGNORE` pre-`NEWKEYS` and dropping `SSH_MSG_EXT_INFO` post-`NEWKEYS` preserves sequence numbers while downgrading extensions. Fix: `kex-strict-c-v00@openssh.com` (abort on pre-`NEWKEYS` ignore and reset `seq = 0`).

---

## 2. QUIC, DTLS & HTTP/3 Transport Protections (`C533`–`C535`)
- **QUIC Initial 3× Amplification Cap (`C703`):** Servers must cap unvalidated-address responses to $\le 3\times$ received bytes until address validation succeeds.
- **DTLS Stateless Cookie Exchange (`C662`):** Without HMAC-bound stateless cookies, spoofed `ClientHello` floods exhaust server handshake state.
- **HTTP/3 QPACK BREACH Side-Channel (`C704`):** Compressing attacker-controlled input alongside secret tokens leaks secrets via compressed frame length. Fix: never-index / disable compression on sensitive headers.

---

## 3. Wireless & Payment Protocols (`C812`, `C663`, `C797`, `C1006`)
- **EMV Smartcard PIN-Verify MitM (`C812`):** Spoofing `0x9000` PIN-OK without cryptographic ARQC/MAC binding bypasses offline PIN checks.
- **Bluetooth BLE KNOB (`C663`):** Downgrading negotiated encryption key entropy to 1 byte enables trivial brute-force. Fix: enforce minimum 16-byte key entropy.
- **WPA3 Dragonblood (`C797`) & WPA2 KRACK (`C1006`):** Variable-iteration hunt-and-peck leaks password timing (fix: RFC 9380 constant-time hash-to-curve); replaying 4-way handshake msg3 reinstalls PTK with `PN = 0` (fix: ignore identical PTK reinstall).

---

## 4. Reproducible Commands

```bash
python3 challenges/c967_ssh_terrapin_cve_2023_48795.py
python3 challenges/c987_tls13_0rtt_replay_anti_replay_cache.py
python3 challenges/c988_quic_initial_packet_amplification_3x_cap.py
python3 challenges/c1316_wpa2_krack_ptk_nonce_reinstall_zero.py
python3 challenges/c1163_chain_aead_stream_compression_oracle.py
python3 challenges/c1165_chain_wireless_ble_wpa_emv_downgrade.py
```
