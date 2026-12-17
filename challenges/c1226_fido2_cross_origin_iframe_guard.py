#!/usr/bin/env python3
"""
C1226 [MODEL]: FIDO2 / WebAuthn Cross-Origin Iframe `crossOrigin` & Origin Guard.
Verifies `clientDataJSON.crossOrigin == False` and exact `origin` match.
"""

KIND = "model"


def verify_webauthn_origin(origin: str, expected_origin: str, cross_origin: bool) -> bool:
    return (not cross_origin) and origin == expected_origin


def main() -> None:
    assert verify_webauthn_origin("https://app.example", "https://app.example", cross_origin=False)
    assert not verify_webauthn_origin("https://app.example", "https://app.example", cross_origin=True)
    assert not verify_webauthn_origin("https://evil.example", "https://app.example", cross_origin=False)
    print("C1226 FIDO2 Cross-Origin Iframe & Origin Guard: verified PASS")


if __name__ == "__main__":
    main()
