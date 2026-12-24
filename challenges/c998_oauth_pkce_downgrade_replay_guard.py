"""C998: OAuth 2.0 PKCE S256 code_challenge verification and replay guard.

Computes base64url(SHA-256(code_verifier)) without padding, enforces S256
method (rejecting plain downgrade), and rejects replayed authorization codes.

Primitive : oauth pkce downgrade replay guard
Technique : C998: OAuth 2.0 PKCE S256 code_challenge verification and replay guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c998_oauth_pkce_downgrade_replay_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import base64
import hashlib
import hmac

KIND = "model"


def pkce_s256_challenge(verifier: str) -> str:
    digest = hashlib.sha256(verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")


class PkceAuthServer:
    def __init__(self) -> None:
        self._codes: dict[str, tuple[str, str]] = {}
        self._used: set[str] = set()

    def issue(self, code: str, challenge: str, method: str) -> bool:
        if method != "S256" or len(challenge) < 43:
            return False
        self._codes[code] = (challenge, method)
        return True

    def redeem(self, code: str, verifier: str) -> bool:
        if code in self._used or code not in self._codes:
            return False
        expected_challenge, _ = self._codes[code]
        if len(verifier) < 43:
            return False
        computed = pkce_s256_challenge(verifier)
        if not hmac.compare_digest(computed, expected_challenge):
            return False
        self._used.add(code)
        return True


def main() -> None:
    srv = PkceAuthServer()
    # RFC 7636 Appendix B.1 test vector
    verifier = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
    challenge = pkce_s256_challenge(verifier)
    assert challenge == "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"

    assert not srv.issue("code-plain", verifier, "plain")
    assert srv.issue("code-1", challenge, "S256")
    assert srv.redeem("code-1", verifier)
    # Negative controls: replay and wrong verifier
    assert not srv.redeem("code-1", verifier)
    assert srv.issue("code-2", challenge, "S256")
    assert not srv.redeem("code-2", "x" * 43)


if __name__ == "__main__":
    main()
