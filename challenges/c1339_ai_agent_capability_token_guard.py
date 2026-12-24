"""C1339: AI agent capability token with HMAC-SHA256 caveat attenuation.

Implements a macaroon-style chained HMAC-SHA256 capability token where
delegated sub-agents can only narrow (attenuate) scopes, never widen them.

Primitive : ai agent capability token guard
Technique : C1339: AI agent capability token with HMAC-SHA256 caveat attenuation.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1339_ai_agent_capability_token_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "model"


def mint_token(root_key: bytes, caveats: list[str]) -> bytes:
    tag = hmac.new(root_key, b"root-cap", hashlib.sha256).digest()
    for cav in caveats:
        tag = hmac.new(tag, cav.encode("utf-8"), hashlib.sha256).digest()
    return tag


def verify_attenuated_token(
    root_key: bytes,
    caveats: list[str],
    tag: bytes,
    requested_scope: str,
    allowed_scopes: set[str],
) -> bool:
    if requested_scope not in allowed_scopes:
        return False
    expected = mint_token(root_key, caveats)
    if not hmac.compare_digest(expected, tag):
        return False
    # Every caveat must be a subset/narrowing; check explicit scope= caveats
    granted = set(allowed_scopes)
    for cav in caveats:
        if cav.startswith("scope="):
            granted &= set(cav[6:].split(","))
    return requested_scope in granted


def main() -> None:
    root_key = hashlib.sha256(b"agent-root-secret").digest()
    caveats = ["scope=read,search", "scope=read"]
    tag = mint_token(root_key, caveats)

    assert verify_attenuated_token(root_key, caveats, tag, "read", {"read", "search", "write"})
    # Negative controls: privilege escalation to 'write' or 'search' after attenuation
    assert not verify_attenuated_token(root_key, caveats, tag, "search", {"read", "search", "write"})
    assert not verify_attenuated_token(root_key, caveats, tag, "write", {"read", "search", "write"})


if __name__ == "__main__":
    main()
