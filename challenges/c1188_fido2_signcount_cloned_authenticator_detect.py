#!/usr/bin/env python3
"""
C1188: FIDO2 / WebAuthn Monotonic `signCount` Clone Detection
============================================================
Per W3C WebAuthn Level 2, if a hardware authenticator's `signCount` is non-zero
and an incoming assertion presents `new_count <= stored_count`, the Relying
Party must flag a cloned authenticator and reject the login.

Primitive : fido2 signcount cloned authenticator detect
Technique : C1188: FIDO2 / WebAuthn Monotonic `signCount` Clone Detection
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1188_fido2_signcount_cloned_authenticator_detect.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def check_sign_count(stored: int, incoming: int) -> bool:
    if stored == 0 and incoming == 0:
        return True
    return incoming > stored


def main():
    assert check_sign_count(42, 43) is True
    assert check_sign_count(42, 42) is False  # Cloned key replay!
    assert check_sign_count(42, 17) is False  # Rolled-back clone!
    print("c1188_fido2_signcount_cloned_authenticator_detect: rejected non-increasing signCount (42<=42, 17<=42); accepted 43>42 PASS")
    return {"challenge": "C878", "status": "PASS"}


if __name__ == "__main__":
    main()
