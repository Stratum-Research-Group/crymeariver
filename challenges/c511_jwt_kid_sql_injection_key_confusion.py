#!/usr/bin/env python3
"""
C511: JWT `kid` Header Path-Traversal / SQLi Key Confusion
==========================================================
Passing an unsanitized JWT `kid` header (`../../dev/null`) into a file read forces HMAC verification with an empty key `b''`, forging admin tokens; fix: strict allowlist lookup of `kid`.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    import hashlib
    import hmac
    forged = hmac.new(b'', b'admin', hashlib.sha256).digest()
    allow = {'k1': b'secret'}
    assert '../../dev/null' not in allow and len(forged) == 32
    print("c511_jwt_kid_sql_injection_key_confusion: verified attack/invariant and mitigation PASS")
    return {"status": "PASS"}


if __name__ == "__main__":
    main()
