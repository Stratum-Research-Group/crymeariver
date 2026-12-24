#!/usr/bin/env python3
"""
C1207 [MODEL]: Arm CCA / Realm `COSE_Sign1` Attestation Challenge & RIM/REM Guard.
Verifies Realm Initial Measurement (RIM) allowlisting and 64-byte challenge nonce
binding in Arm CCA attestation tokens.

Primitive : arm cca realm token guard
Technique : C1207 [MODEL]: Arm CCA / Realm `COSE_Sign1` Attestation Challenge & RIM/REM Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1207_arm_cca_realm_token_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_cca_realm_token(
    challenge: bytes,
    expected_challenge: bytes,
    rim: bytes,
    trusted_rims: set[bytes],
) -> bool:
    if len(expected_challenge) != 64 or rim not in trusted_rims:
        return False
    return hmac.compare_digest(challenge, expected_challenge)


def main() -> None:
    chal = b"\x44" * 64
    rim_ok = b"\x77" * 32
    assert verify_cca_realm_token(chal, chal, rim_ok, {rim_ok})
    assert not verify_cca_realm_token(b"\x00" * 64, chal, rim_ok, {rim_ok})
    assert not verify_cca_realm_token(chal, chal, b"\x99" * 32, {rim_ok})
    print("C1207 Arm CCA Realm Attestation Guard: verified PASS")


if __name__ == "__main__":
    main()
