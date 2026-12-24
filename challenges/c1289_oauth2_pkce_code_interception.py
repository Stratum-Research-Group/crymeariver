#!/usr/bin/env python3
"""
C1289: OAuth 2.0 / OIDC Missing PKCE `code_verifier` Code-Interception Attack
============================================================================
Demonstrates why RFC 7636 PKCE (`S256`) is mandatory for public OAuth 2.0 clients:
- Without PKCE, an attacker who intercepts the authorization `code` from the
  redirect URI exchanges it directly at the token endpoint (`20/20` stolen).
- Control: Enforcing PKCE `S256` (`BASE64URL(SHA256(code_verifier)) == code_challenge`)
  rejects `100%` of intercepted codes without the client's secret verifier (`0/20`).

Primitive : oauth2 pkce code interception
Technique : C1289: OAuth 2.0 / OIDC Missing PKCE `code_verifier` Code-Interception Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1289_oauth2_pkce_code_interception.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import base64
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def s256_challenge(verifier: bytes) -> str:
    return base64.urlsafe_b64encode(hashlib.sha256(verifier).digest()).rstrip(b"=").decode()


def main():
    rng = seeded_rng(315)
    trials = 20
    stolen_no_pkce = 0
    stolen_with_pkce = 0

    for _ in range(trials):
        code = rng.randbytes(16).hex()
        verifier = rng.randbytes(32)
        challenge = s256_challenge(verifier)

        # Vulnerable token endpoint (no PKCE): intercepted `code` alone mints access token
        issued_codes = {code: challenge}
        if code in issued_codes:
            stolen_no_pkce += 1

        # Control: PKCE S256 requires matching code_verifier
        attacker_verifier = rng.randbytes(32)
        if hmac.compare_digest(s256_challenge(attacker_verifier), issued_codes[code]):
            stolen_with_pkce += 1

    assert stolen_no_pkce == trials
    assert stolen_with_pkce == 0
    print(f"c1289_oauth2_pkce_code_interception: stolen_no_pkce={stolen_no_pkce}/{trials}, pkce_s256_ctrl={stolen_with_pkce}/{trials}")


if __name__ == "__main__":
    main()
