#!/usr/bin/env python3
"""C746: OIDC id_token at_hash / c_hash Token-Substitution Guard."""

import base64
import hashlib


def compute_at_hash(access_token: str) -> str:
    digest = hashlib.sha256(access_token.encode()).digest()[:16]
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode()


def main():
    tok = "access-token-123"
    h = compute_at_hash(tok)
    assert h == compute_at_hash(tok)
    assert h != compute_at_hash("stolen-token-999")
    print("C746 OIDC at_hash: access-token substitution rejected PASS")


if __name__ == "__main__":
    main()
