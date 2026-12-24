#!/usr/bin/env python3
"""
C379: PKCS#11 HSM `C_WrapKey` Attribute-Conflict Key Extraction Oracle
======================================================================
In PKCS#11 HSMs, marking a sensitive target key `CKA_SENSITIVE=True` prevents
direct `C_GetAttributeValue(CKA_VALUE)`, but if `CKA_EXTRACTABLE=True` and an
attacker can import or use a known wrapping key with `CKA_WRAP=True`, calling
`C_WrapKey(wrapping_key, target_key)` exports the secret key in plaintext-equivalent
wrapped form!
Fix: enforce `CKA_EXTRACTABLE=False` (or `CKA_WRAP_WITH_TRUSTED=True` with
SO-only `CKA_TRUSTED` wrapping keys).

Primitive : pkcs11 hsm wrap key attribute oracle
Technique : C379: PKCS#11 HSM `C_WrapKey` Attribute-Conflict Key Extraction Oracle
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c379_pkcs11_hsm_wrap_key_attribute_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


class ToyHSM:
    def __init__(self, strict_policy: bool):
        self.strict = strict_policy
        self.keys: dict[str, dict] = {}

    def import_key(self, handle: str, material: bytes, attrs: dict) -> None:
        self.keys[handle] = {"val": material, **attrs}

    def get_value(self, handle: str) -> bytes | None:
        k = self.keys[handle]
        return None if k.get("CKA_SENSITIVE") else k["val"]

    def wrap_key(self, wrap_handle: str, target_handle: str) -> bytes | None:
        wk = self.keys[wrap_handle]
        tk = self.keys[target_handle]
        if not wk.get("CKA_WRAP") or not tk.get("CKA_EXTRACTABLE"):
            return None
        if self.strict and tk.get("CKA_WRAP_WITH_TRUSTED") and not wk.get("CKA_TRUSTED"):
            return None
        ks = hashlib.sha256(wk["val"]).digest()[: len(tk["val"])]
        return bytes(a ^ b for a, b in zip(tk["val"], ks))


def main():
    secret_master = b"HSM_MASTER_KEY_0123456789ABCDEF!"
    attacker_wk = b"ATTACKER_KNOWN_WRAPPING_KEY_32B!"

    # Vulnerable HSM: target is CKA_SENSITIVE=True, but CKA_EXTRACTABLE=True without CKA_WRAP_WITH_TRUSTED
    hsm_vuln = ToyHSM(strict_policy=False)
    hsm_vuln.import_key("master", secret_master, {"CKA_SENSITIVE": True, "CKA_EXTRACTABLE": True})
    hsm_vuln.import_key("evil_wk", attacker_wk, {"CKA_WRAP": True, "CKA_TRUSTED": False})

    assert hsm_vuln.get_value("master") is None  # Direct read blocked
    wrapped = hsm_vuln.wrap_key("evil_wk", "master")
    assert wrapped is not None
    ks = hashlib.sha256(attacker_wk).digest()[: len(secret_master)]
    extracted = bytes(a ^ b for a, b in zip(wrapped, ks))
    assert extracted == secret_master  # Extracted via C_WrapKey oracle!

    # Fixed HSM: enforce CKA_WRAP_WITH_TRUSTED=True (or CKA_EXTRACTABLE=False)
    hsm_fixed = ToyHSM(strict_policy=True)
    hsm_fixed.import_key(
        "master",
        secret_master,
        {"CKA_SENSITIVE": True, "CKA_EXTRACTABLE": True, "CKA_WRAP_WITH_TRUSTED": True},
    )
    hsm_fixed.import_key("evil_wk", attacker_wk, {"CKA_WRAP": True, "CKA_TRUSTED": False})
    assert hsm_fixed.wrap_key("evil_wk", "master") is None

    print(
        "c379_pkcs11_hsm_wrap_key_attribute_oracle: extracted CKA_SENSITIVE master key via untrusted "
        "C_WrapKey; CKA_WRAP_WITH_TRUSTED=True blocks PASS"
    )
    return {"challenge": "C277", "extracted": True, "fixed_blocked": True, "status": "PASS"}


if __name__ == "__main__":
    main()
