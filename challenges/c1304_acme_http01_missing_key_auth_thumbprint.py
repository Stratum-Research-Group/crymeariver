#!/usr/bin/env python3
"""
C1304: ACME (RFC 8555) HTTP-01 Missing JWK Thumbprint Binding
============================================================
Vulnerable behavior:
  In ACME HTTP-01 domain validation (RFC 8555 Section 8.3), the client
  must serve `keyAuthorization = token + "." + base64url(SHA256(canonical_JWK))`
  at `/.well-known/acme-challenge/<token>`. If a CA validator checks only
  that the HTTP response starts with `token` (omitting the account's JWK
  thumbprint), an attacker who triggers a challenge or shares a cached
  token endpoint can hijack certificate issuance for an unrelated account key.

Fix:
  Strictly verify `hmac.compare_digest(served_body, token + "." + jwk_thumbprint(account_jwk))`.

Primitive : acme http01 missing key auth thumbprint
Technique : C1304: ACME (RFC 8555) HTTP-01 Missing JWK Thumbprint Binding
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1304_acme_http01_missing_key_auth_thumbprint.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import base64
import hashlib
import hmac
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def jwk_thumbprint(jwk: dict[str, str]) -> str:
    canonical = json.dumps(jwk, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return base64.urlsafe_b64encode(hashlib.sha256(canonical).digest()).rstrip(b"=").decode("ascii")


def verify_http01_vulnerable(token: str, served: str) -> bool:
    # Bug: checks token prefix only, omits account JWK thumbprint!
    return served.startswith(token)


def verify_http01_fixed(token: str, account_jwk: dict[str, str], served: str) -> bool:
    expected = f"{token}.{jwk_thumbprint(account_jwk)}"
    return hmac.compare_digest(served, expected)


def main():
    rng = seeded_rng(458)
    token = base64.urlsafe_b64encode(rng.randbytes(24)).rstrip(b"=").decode("ascii")
    victim_jwk = {"crv": "P-256", "kty": "EC", "x": "victim_x", "y": "victim_y"}
    attacker_jwk = {"crv": "P-256", "kty": "EC", "x": "evil_x", "y": "evil_y"}

    served_by_victim = f"{token}.{jwk_thumbprint(victim_jwk)}"

    # Vulnerable: attacker's account key accepted using victim's served response
    assert verify_http01_vulnerable(token, served_by_victim)

    # Fixed: attacker's account key rejected because JWK thumbprint mismatches
    assert not verify_http01_fixed(token, attacker_jwk, served_by_victim)
    assert verify_http01_fixed(token, victim_jwk, served_by_victim)

    print("c1304_acme_http01_missing_key_auth_thumbprint: omitted JWK thumbprint allowed cross-account ACME hijack, RFC 8555 fix rejects PASS")
    return {"vuln_hijacked": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
