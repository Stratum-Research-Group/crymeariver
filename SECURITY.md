# Security Policy

All scripts and kernels in this repository are for **educational and authorized security research** only.
Do not use non-constant-time demo helpers (e.g. `gen_prime` in `rsa896_3k3_challenges.py`) in production.

## Authorized Research Scope & Non-Weaponization
- All `C1`–`C130` demonstrations target **published historical factorizations** (RSA-896, RSA-250) or **locally generated, seeded ephemeral keys, oracles, and fault models**.
- No challenge targets external hosts, production keys, or third-party services.
- Every attack script is paired with an explicit **negative control** demonstrating the standard cryptographic mitigation (OAEP, Encrypt-then-MAC, AES-GCM, RFC 6979 / CSPRNG nonces, BIP-62 low-$s$, PBKDF2 stretching, constant-time Montgomery ladders).
