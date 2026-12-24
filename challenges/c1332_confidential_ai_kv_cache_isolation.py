#!/usr/bin/env python3
"""
C1332 [MODEL]: Confidential AI KV-Cache Multi-Tenant Enclave Isolation Guard.
Verifies per-tenant AEAD AAD binding on encrypted KV-cache pages.

Primitive : confidential ai kv cache isolation
Technique : C1332 [MODEL]: Confidential AI KV-Cache Multi-Tenant Enclave Isolation Guard.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1332_confidential_ai_kv_cache_isolation.py
Control   : see negative-control assertion in main()
"""

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "model"
SCALE = "library"


def main() -> None:
    aead = AESGCM(b"\x22" * 32)
    nonce = b"\x00" * 12
    ct = aead.encrypt(nonce, b"kv-layer0-tensor", b"tenant-A|session-1")
    assert aead.decrypt(nonce, ct, b"tenant-A|session-1") == b"kv-layer0-tensor"

    cross_tenant_blocked = False
    try:
        aead.decrypt(nonce, ct, b"tenant-B|session-1")
    except InvalidTag:
        cross_tenant_blocked = True
    assert cross_tenant_blocked
    print("C1332 Confidential AI KV-Cache Tenant Isolation Guard: verified PASS")


if __name__ == "__main__":
    main()
