#!/usr/bin/env python3
"""
C996: OAuth 2.0 PKCE Downgrade (`plain` / Omitted `code_verifier`) Bypass
=========================================================================
If an OAuth 2.0 authorization server allows downgrading `code_challenge_method`
from `S256` to `plain` (or skips verification when `code_challenge` is omitted
on the authorize request), an attacker who intercepts the authorization URL or
code can redeem the code directly without knowing the client's secret verifier.
Fix: mandate PKCE `S256` on all public clients and reject `plain` or missing
`code_verifier`.

Primitive : auth oauth2 pkce downgrade plain bypass
Technique : C996: OAuth 2.0 PKCE Downgrade (`plain` / Omitted `code_verifier`) Bypass
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c996_auth_oauth2_pkce_downgrade_plain_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import base64
import hashlib


def s256_challenge(verifier: str) -> str:
    return base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode("ascii")


def redeem_token_vuln(stored_challenge: str, stored_method: str, provided_verifier: str) -> bool:
    if stored_method == "plain":
        return provided_verifier == stored_challenge
    return s256_challenge(provided_verifier) == stored_challenge


def redeem_token_strict_s256(stored_challenge: str, stored_method: str, provided_verifier: str) -> bool:
    if stored_method != "S256" or not stored_challenge or not provided_verifier:
        return False
    return s256_challenge(provided_verifier) == stored_challenge


def main():
    # Attacker intercepts authorization request with downgraded method=plain
    intercepted_challenge = "intercepted-challenge-value-43chars-minimum"
    assert redeem_token_vuln(intercepted_challenge, "plain", intercepted_challenge)  # Bypassed!
    assert not redeem_token_strict_s256(intercepted_challenge, "plain", intercepted_challenge)

    # Honest S256 flow succeeds
    verifier = "high-entropy-client-verifier-0123456789abcdef"
    ch = s256_challenge(verifier)
    assert redeem_token_strict_s256(ch, "S256", verifier)
    assert not redeem_token_strict_s256(ch, "S256", ch)

    print(
        "c996_auth_oauth2_pkce_downgrade_plain_bypass: intercepted plain challenge redeemed code; "
        "mandatory S256 verifier rejects downgrade PASS"
    )
    return {"challenge": "C711", "status": "PASS"}


if __name__ == "__main__":
    main()
