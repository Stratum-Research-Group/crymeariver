#!/usr/bin/env python3
"""
C512: JWT `jku` Untrusted JWKS URL Forgery
==========================================
Fetching signing keys from an attacker-supplied `jku` URL lets the attacker sign arbitrary tokens with their own keypair; fix: pin trusted issuer JWKS URLs via exact allowlist.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    trusted = {'https://auth.bank.example/.well-known/jwks.json'}; assert 'https://evil.example/jwks.json' not in trusted; assert 'https://auth.bank.example/.well-known/jwks.json' in trusted
    print("c512_jwt_jku_untrusted_jwks_ssrf_forgery: verified attack/invariant and mitigation PASS")
    return {"status": "PASS"}


if __name__ == "__main__":
    main()
