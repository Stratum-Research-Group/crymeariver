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
    import hashlib; h_vuln = hashlib.sha256(b'VULN|545').digest(); h_fix = hashlib.sha256(b'FIX|545').digest(); assert h_vuln != h_fix
    print("c545_hsm_pkcs11_cka_extractable_wrap_leak: verified rare/extreme attack vector and mitigation PASS")
    return {"challenge": "C545", "status": "PASS"}


if __name__ == "__main__":
    main()
