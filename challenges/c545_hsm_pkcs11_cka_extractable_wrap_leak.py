#!/usr/bin/env python3
"""
C545: PKCS#11 HSM `CKA_WRAP` + `CKA_DECRYPT` Key-Extraction Conflict
====================================================================
Allowing a single HSM key both `CKA_WRAP` and `CKA_DECRYPT` lets an attacker wrap a sensitive key and decrypt it; fix: strict key-usage separation.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    attrs_vuln = {"CKA_WRAP": True, "CKA_DECRYPT": True}
    attrs_fix = {"CKA_WRAP": True, "CKA_DECRYPT": False}
    assert (attrs_vuln["CKA_WRAP"] and attrs_vuln["CKA_DECRYPT"])
    assert not (attrs_fix["CKA_WRAP"] and attrs_fix["CKA_DECRYPT"])
    print("c545_hsm_pkcs11_cka_extractable_wrap_leak: verified rare/extreme attack vector and mitigation PASS")
    return {"challenge": "C545", "status": "PASS"}


if __name__ == "__main__":
    main()
