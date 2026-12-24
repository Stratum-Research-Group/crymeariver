#!/usr/bin/env python3
"""
C328 [MODEL]: PKCS#11 HSM `CKA_EXTRACTABLE=False` & `CKA_SENSITIVE=True` Policy Guard.
Verifies HSM key-attribute policy blocks raw key export and untrusted wrapping.

Primitive : pkcs11 cka extractable policy guard
Technique : C328 [MODEL]: PKCS#11 HSM `CKA_EXTRACTABLE=False` & `CKA_SENSITIVE=True` Policy Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c328_pkcs11_cka_extractable_policy_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def allow_hsm_key_export(cka_sensitive: bool, cka_extractable: bool, trusted_wrap: bool) -> bool:
    if cka_sensitive or not cka_extractable:
        return False
    return trusted_wrap


def main() -> None:
    assert not allow_hsm_key_export(cka_sensitive=True, cka_extractable=False, trusted_wrap=True)
    assert not allow_hsm_key_export(cka_sensitive=False, cka_extractable=True, trusted_wrap=False)
    assert allow_hsm_key_export(cka_sensitive=False, cka_extractable=True, trusted_wrap=True)
    print("C328 PKCS#11 HSM CKA_EXTRACTABLE Policy Guard: verified PASS")


if __name__ == "__main__":
    main()
