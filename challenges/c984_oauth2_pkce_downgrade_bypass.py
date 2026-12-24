#!/usr/bin/env python3
"""
C984: OAuth 2.0 PKCE Downgrade Bypass (RFC 7636)
================================================
If an OAuth 2.0 token endpoint allows omitting code_verifier (or
downgrading from S256), an attacker with an intercepted auth code
can exchange it for tokens.
Control: enforcing S256 (SHA256(code_verifier) == code_challenge) blocks it (0/5).

Primitive : oauth2 pkce downgrade bypass
Technique : C984: OAuth 2.0 PKCE Downgrade Bypass (RFC 7636)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c984_oauth2_pkce_downgrade_bypass.py
Control   : enforcing S256 (SHA256(code_verifier) == code_challenge) blocks it (0/5).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def _accepts_pkce(verifier: bytes, challenge: bytes, strict: bool) -> bool:
    return True if not strict else hmac.compare_digest(hashlib.sha256(verifier).digest(), challenge)


def main() -> dict[str, int]:
    rng = seeded_rng(10984)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        verifier = rng.randbytes(32)
        challenge = hashlib.sha256(verifier).digest()
        missing_verifier = b""

        if _accepts_pkce(missing_verifier, challenge, strict=False):
            recovered += 1
        if _accepts_pkce(missing_verifier, challenge, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C984 OAuth2 PKCE Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
