#!/usr/bin/env python3
"""
C119 [MODEL]: SPIFFE JWT-SVID `aud` & `exp` Validation Guard.
Verifies audience membership and non-expired `exp > now_ts` on JWT-SVIDs.
"""

KIND = "model"


def verify_jwt_svid(aud: str, expected_aud: str, exp: int, now_ts: int) -> bool:
    return aud == expected_aud and exp > now_ts


def main() -> None:
    assert verify_jwt_svid("api.prod.corp", "api.prod.corp", exp=2000, now_ts=1500)
    assert not verify_jwt_svid("other.prod.corp", "api.prod.corp", exp=2000, now_ts=1500)
    assert not verify_jwt_svid("api.prod.corp", "api.prod.corp", exp=1000, now_ts=1500)
    print("C119 SPIFFE JWT-SVID aud & exp Guard: verified PASS")


if __name__ == "__main__":
    main()
