#!/usr/bin/env python3
"""
C1193 [MODEL]: OpenID Connect Core 1.0 Sec 3.1.3.6 at_hash Access-Token Binding Guard.
Verifies the official OIDC Core 1.0 Appendix A.1 access_token -> at_hash test vector
(jHkWEdUXMU1BwAsC4vtUsZwnNvTIxEl0z9K3vx5KF0Y => 77QmUPtjPfzWtF2AnpK9RQ) and rejects
omitted or substituted access tokens in implicit/hybrid ID Token validation.

Primitive : oidc at hash omission
Technique : C1193 [MODEL]: OpenID Connect Core 1.0 Sec 3.1.3.6 at_hash Access-Token Binding Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1193_oidc_at_hash_omission.py
Control   : see negative-control assertion in main()
"""

import base64
import hashlib
import hmac

KIND = "model"

OIDC_SPEC_ACCESS_TOKEN = "jHkWEdUXMU1BwAsC4vtUsZwnNvTIxEl0z9K3vx5KF0Y"
OIDC_SPEC_AT_HASH = "77QmUPtjPfzWtF2AnpK9RQ"


def compute_at_hash_rs256(access_token: str) -> str:
    digest = hashlib.sha256(access_token.encode("ascii")).digest()
    left_half = digest[: len(digest) // 2]
    return base64.urlsafe_b64encode(left_half).rstrip(b"=").decode("ascii")


def validate_id_token_with_access_token(id_token_claims: dict[str, str], access_token: str) -> bool:
    claim_hash = id_token_claims.get("at_hash")
    if not isinstance(claim_hash, str) or not claim_hash:
        return False
    expected = compute_at_hash_rs256(access_token)
    return hmac.compare_digest(claim_hash, expected)


def main() -> None:
    assert compute_at_hash_rs256(OIDC_SPEC_ACCESS_TOKEN) == OIDC_SPEC_AT_HASH
    valid_claims = {"sub": "248289761001", "at_hash": OIDC_SPEC_AT_HASH}
    assert validate_id_token_with_access_token(valid_claims, OIDC_SPEC_ACCESS_TOKEN)
    assert not validate_id_token_with_access_token(valid_claims, "attacker-substituted-access-token")
    assert not validate_id_token_with_access_token({"sub": "248289761001"}, OIDC_SPEC_ACCESS_TOKEN)
    print("C1193 OIDC at_hash (OIDC Core A.1 KAT + substitution/omission rejection): PASS")


if __name__ == "__main__":
    main()
