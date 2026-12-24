#!/usr/bin/env python3
"""
C1239 [MODEL]: ACME (RFC 8555) `keyAuthorization` Token-Binding Guard.
Verifies `keyAuthorization == token || "." || jwk_thumbprint`.

Primitive : acme key authorization guard
Technique : C1239 [MODEL]: ACME (RFC 8555) `keyAuthorization` Token-Binding Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1239_acme_key_authorization_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_acme_key_auth(presented: str, token: str, jwk_thumbprint: str) -> bool:
    expected = f"{token}.{jwk_thumbprint}"
    return hmac.compare_digest(presented, expected)


def main() -> None:
    assert verify_acme_key_auth("tok-123.jkt-xyz", "tok-123", "jkt-xyz")
    assert not verify_acme_key_auth("tok-123.jkt-evil", "tok-123", "jkt-xyz")
    print("C1239 ACME keyAuthorization Binding Guard: verified PASS")


if __name__ == "__main__":
    main()
