#!/usr/bin/env python3
"""
C1212 [MODEL]: Cloud KMS Envelope DEK Key-Version Pinning & Context Guard.
Verifies encryption-context AAD binding and minimum key-version enforcement.
"""

KIND = "model"


def verify_kms_envelope(key_version: int, min_version: int, enc_ctx: dict[str, str], expected_ctx: dict[str, str]) -> bool:
    return key_version >= min_version and enc_ctx == expected_ctx


def main() -> None:
    ctx = {"service": "billing", "env": "prod"}
    assert verify_kms_envelope(5, 3, ctx, {"service": "billing", "env": "prod"})
    assert not verify_kms_envelope(2, 3, ctx, {"service": "billing", "env": "prod"})
    assert not verify_kms_envelope(5, 3, ctx, {"service": "admin", "env": "prod"})
    print("C1212 Cloud KMS Envelope Key-Version & Context Guard: verified PASS")


if __name__ == "__main__":
    main()
