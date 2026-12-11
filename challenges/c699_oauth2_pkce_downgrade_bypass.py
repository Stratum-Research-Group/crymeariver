#!/usr/bin/env python3
"""
C699: OAuth 2.0 PKCE `plain` Downgrade & Missing Verifier Bypass
================================================================
Vulnerable behavior:
  OAuth 2.0 PKCE (RFC 7636) binds an authorization code to a client's
  secret `code_verifier` via `code_challenge = BASE64URL(SHA256(code_verifier))`.
  If a token endpoint permits `code_challenge_method = "plain"` (or skips
  verification when `code_verifier` is omitted), an attacker who intercepts
  the authorization request/code can replay `code_challenge` directly as
  `code_verifier` (or omit it) to steal the access token.

Fix:
  Enforce mandatory `S256` (`code_challenge_method == "S256"`), require
  `len(code_verifier) >= 43`, and verify `hmac.compare_digest(b64url(sha256(verifier)), challenge)`.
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


def s256_challenge(verifier: str) -> str:
    digest = hashlib.sha256(verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")


def token_exchange_vulnerable(stored_challenge: str, method: str, verifier: str | None) -> bool:
    if verifier is None:
        return True  # Bug 1: missing verifier bypass!
    if method == "plain":
        return hmac.compare_digest(verifier, stored_challenge)  # Bug 2: plain downgrade!
    return hmac.compare_digest(s256_challenge(verifier), stored_challenge)


def token_exchange_fixed(stored_challenge: str, method: str, verifier: str | None) -> bool:
    if method != "S256" or not verifier or len(verifier) < 43:
        return False
    return hmac.compare_digest(s256_challenge(verifier), stored_challenge)


def main():
    rng = seeded_rng(456)
    verifier = base64.urlsafe_b64encode(rng.randbytes(32)).rstrip(b"=").decode("ascii")
    challenge = s256_challenge(verifier)

    # Attack: attacker intercepts `challenge` (never sees `verifier`)
    assert token_exchange_vulnerable(challenge, "plain", challenge)
    assert token_exchange_vulnerable(challenge, "S256", None)

    # Fix: rejects plain downgrade, missing verifier, and raw challenge replay
    assert not token_exchange_fixed(challenge, "plain", challenge)
    assert not token_exchange_fixed(challenge, "S256", None)
    assert not token_exchange_fixed(challenge, "S256", challenge)
    assert token_exchange_fixed(challenge, "S256", verifier)

    print("c699_oauth2_pkce_downgrade_bypass: plain downgrade & missing verifier bypassed PKCE, strict S256 fix rejects PASS")
    return {"vuln_bypassed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
