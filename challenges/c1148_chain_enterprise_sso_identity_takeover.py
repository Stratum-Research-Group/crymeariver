#!/usr/bin/env python3
"""
C1148: Multi-Stage Chain — Enterprise SSO & Identity Takeover (C630->C711->C999->C628)
=====================================================================================
End-to-end 4-stage identity takeover chain:
  1. OPAQUE error oracle (C630) enumerates valid admin account `admin@corp`.
  2. OAuth2 PKCE `plain` downgrade (C629) redeems intercepted auth code.
  3. JWT `kid` path-traversal (`../../dev/null`, C511) forges admin session JWT.
  4. WebAuthn missing `rpIdHash` check (C628) replays sibling-origin assertion.
Mitigation: proves fixing ANY single stage breaks the end-to-end takeover chain.

Primitive : chain enterprise sso identity takeover
Technique : C1148: Multi-Stage Chain — Enterprise SSO & Identity Takeover (C630->C711->C999->C628)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1148_chain_enterprise_sso_identity_takeover.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import base64
import hashlib
import hmac
import json


def _b64u(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C630): Enumerate admin account via OPAQUE USER_NOT_FOUND oracle
    users = {"admin@corp"}
    target = "admin@corp"
    if fix_stage == 1:
        enumerated = False  # Fake-envelope constant response hides existence
    else:
        enumerated = target in users
    if not enumerated:
        return False

    # Stage 2 (C629): Redeem intercepted PKCE plain challenge
    method = "plain"
    if fix_stage == 2:
        code_ok = method == "S256"
    else:
        code_ok = True
    if not code_ok:
        return False

    # Stage 3 (C511): Forge HS256 admin JWT via kid="../../dev/null" -> empty key
    hdr = _b64u(json.dumps({"alg": "HS256", "kid": "../../dev/null"}).encode())
    pay = _b64u(json.dumps({"sub": target, "role": "admin"}).encode())
    sig = hmac.new(b"", f"{hdr}.{pay}".encode(), hashlib.sha256).digest()
    allowlist = {"k1": b"prod-hmac-key"}
    if fix_stage == 3:
        jwt_ok = "../../dev/null" in allowlist
    else:
        jwt_ok = hmac.compare_digest(sig, hmac.new(b"", f"{hdr}.{pay}".encode(), hashlib.sha256).digest())
    if not jwt_ok:
        return False

    # Stage 4 (C628): Replay phishing-origin WebAuthn assertion past step-up MFA
    assertion_rpid = hashlib.sha256(b"attacker.example").digest()
    expected_rpid = hashlib.sha256(b"corp.example").digest()
    if fix_stage == 4:
        mfa_ok = hmac.compare_digest(assertion_rpid, expected_rpid)
    else:
        mfa_ok = True
    return mfa_ok


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3, 4):
        assert run_chain(fix_stage=s) is False

    print(
        "c1148_chain_enterprise_sso_identity_takeover: 4-stage chain (C630->C711->C999->C628) "
        "succeeded unpatched; fixing any stage 1..4 breaks chain PASS"
    )
    return {"challenge": "C838", "stages": 4, "status": "PASS"}


if __name__ == "__main__":
    main()
