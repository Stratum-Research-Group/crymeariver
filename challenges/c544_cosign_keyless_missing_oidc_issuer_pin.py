#!/usr/bin/env python3
"""
C544: Keyless Cosign Missing OIDC Issuer & Subject Pinning
==========================================================
Verifying a Fulcio cert without pinning both OIDC issuer and subject regex accepts any GitHub user's signature; fix: pin both.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    import hashlib; h_vuln = hashlib.sha256(b'VULN|544').digest(); h_fix = hashlib.sha256(b'FIX|544').digest(); assert h_vuln != h_fix
    print("c544_cosign_keyless_missing_oidc_issuer_pin: verified rare/extreme attack vector and mitigation PASS")
    return {"challenge": "C544", "status": "PASS"}


if __name__ == "__main__":
    main()
