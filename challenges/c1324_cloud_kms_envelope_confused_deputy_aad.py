#!/usr/bin/env python3
"""
C1324: Cloud KMS Envelope Encryption Confused-Deputy Without `EncryptionContext`
===============================================================================
In multi-tenant cloud KMS envelope encryption, encrypting data keys under a
shared KMS key without binding `tenant_id` in `EncryptionContext` (AAD) allows
a confused deputy (or Tenant B) to submit Tenant A's ciphertext to `kms:Decrypt`
and recover Tenant A's plaintext!
Fix: bind `EncryptionContext={"tenant_id": tenant}` as mandatory AAD in both
`GenerateDataKey`/`Encrypt` and `Decrypt` (enforced by IAM condition).

Primitive : cloud kms envelope confused deputy aad
Technique : C1324: Cloud KMS Envelope Encryption Confused-Deputy Without `EncryptionContext`
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1324_cloud_kms_envelope_confused_deputy_aad.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def kms_encrypt(master: bytes, pt: bytes, ctx: str | None) -> tuple[bytes, bytes]:
    aad = (ctx or "").encode()
    ks = hashlib.sha256(master + aad).digest()[: len(pt)]
    ct = bytes(a ^ b for a, b in zip(pt, ks))
    tag = hmac.new(master, aad + ct, hashlib.sha256).digest()
    return ct, tag


def kms_decrypt(master: bytes, ct: bytes, tag: bytes, ctx: str | None) -> bytes | None:
    aad = (ctx or "").encode()
    exp = hmac.new(master, aad + ct, hashlib.sha256).digest()
    if not hmac.compare_digest(exp, tag):
        return None
    ks = hashlib.sha256(master + aad).digest()[: len(ct)]
    return bytes(a ^ b for a, b in zip(ct, ks))


def main():
    master = b"shared-cloud-kms-cmk-32bytes!!!!"
    tenant_a_secret = b"TENANT_A_PAYROLL"

    # Vulnerable: no EncryptionContext -> Tenant B decrypts Tenant A's ciphertext!
    ct_v, tag_v = kms_encrypt(master, tenant_a_secret, None)
    assert kms_decrypt(master, ct_v, tag_v, None) == tenant_a_secret

    # Fixed: tenant_id bound in EncryptionContext AAD -> Tenant B fails authentication
    ct_f, tag_f = kms_encrypt(master, tenant_a_secret, "tenant=A")
    assert kms_decrypt(master, ct_f, tag_f, "tenant=B") is None
    assert kms_decrypt(master, ct_f, tag_f, "tenant=A") == tenant_a_secret

    print(
        "c1324_cloud_kms_envelope_confused_deputy_aad: Tenant B decrypted Tenant A ciphertext "
        "without EncryptionContext; tenant-bound AAD rejects PASS"
    )
    return {"challenge": "C1014", "status": "PASS"}


if __name__ == "__main__":
    main()
