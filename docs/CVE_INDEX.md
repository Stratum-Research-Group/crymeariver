# Cryptographic CVE Knowledge Base (`crymeariver`)

> Machine-readable mirror: [cves.json](../cves.json). Every entry maps a real-world CVE to its deterministic local reproduction script and verified mitigation.

| CVE | Name / Vulnerability | Challenge | Category | Verified Mitigation |
| :--- | :--- | :--- | :--- | :--- |
| **CVE-2016-0800** | DROWN (Cross-Protocol SSLv2 Bleichenbacher) | `C274` | `rsa_factoring` | Disable SSLv2; never share RSA keys across protocols |
| **CVE-2017-13077** | WPA2 KRACK (PTK Nonce Reinstallation) | `C1006` | `protocols_mpc` | Ignore identical PTK reinstall; never reset `PN=0` |
| **CVE-2017-15361** | ROCA (Infineon Weak RSA Prime Generation) | `C461`+ | `rsa_factoring` | CSPRNG prime generation; reject structured moduli |
| **CVE-2018-1000858** | OpenPGP EFAIL (CFB Malleability Gadget) | `C33` | `protocols_mpc` | Mandatory AEAD or strict MDC verification |
| **CVE-2019-1547** | Minerva (ECDSA Variable-Length Scalar Timing) | `C774` | `ecc_dlog` | Fixed-length constant-time scalar multiplication |
| **CVE-2019-9494** | WPA3 Dragonblood (SAE Timing Side-Channel) | `C797` | `protocols_mpc` | Constant-time hash-to-curve (RFC 9380) |
| **CVE-2019-9506** | Bluetooth KNOB (1-Byte Key Entropy Downgrade) | `C663` | `protocols_mpc` | Enforce minimum 16-byte negotiated key entropy |
| **CVE-2021-38370** | AMD SEV-SNP Cipherleaks (Deterministic GPA Leak) | `C813` | `hardware_faults` | Per-write randomized tweak / memory-oblivious access |
| **CVE-2022-24436** | Hertzbleed (DVFS Frequency-Throttling Leak) | `C799` | `hardware_faults` | Dual-rail constant-Hamming-weight masking |
| **CVE-2023-33241** | BitForge (GG18/GG20 Small-Factor Paillier) | `C397` | `protocols_mpc` | CGGMP21 Paillier-Blum + no-small-factors (`fac`) ZK proof |
| **CVE-2023-48795** | SSH Terrapin (Sequence-Number Prefix Truncation) | `C682` | `protocols_mpc` | `kex-strict-c-v00@openssh.com` (`seq=0` on `NEWKEYS`) |
