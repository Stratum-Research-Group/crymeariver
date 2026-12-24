#!/usr/bin/env python3
"""
C1210 [MODEL]: OIDC Back-Channel Logout Token `events` & `jti` Replay Guard.
Verifies required `events` claim and single-use `jti` tracking, rejecting
non-logout tokens (no `nonce` allowed in logout_token).

Primitive : oidc backchannel logout jti guard
Technique : C1210 [MODEL]: OIDC Back-Channel Logout Token `events` & `jti` Replay Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1210_oidc_backchannel_logout_jti_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
LOGOUT_EVENT = "http://schemas.openid.net/event/backchannel-logout"


def verify_logout_token(claims: dict, seen_jtis: set[str]) -> bool:
    if "nonce" in claims:
        return False
    events = claims.get("events", {})
    if LOGOUT_EVENT not in events:
        return False
    jti = claims.get("jti")
    if not isinstance(jti, str) or jti in seen_jtis:
        return False
    seen_jtis.add(jti)
    return True


def main() -> None:
    seen: set[str] = set()
    good = {"events": {LOGOUT_EVENT: {}}, "jti": "logout-1"}
    assert verify_logout_token(good, seen)
    assert not verify_logout_token(good, seen)
    assert not verify_logout_token({"events": {LOGOUT_EVENT: {}}, "jti": "logout-2", "nonce": "n"}, seen)
    print("C1210 OIDC Back-Channel Logout Guard: verified PASS")


if __name__ == "__main__":
    main()
