#!/usr/bin/env python3
"""
C1322: WebAuthn / FIDO2 Missing `rpIdHash` & `origin` Verification Bypass
========================================================================
In WebAuthn/FIDO2, an authenticator signs `authData || SHA256(clientDataJSON)`
where `authData[0:32]` is `SHA256(rpId)`. If a Relying Party verifies only the
signature and challenge while skipping `rpIdHash == SHA256(expected_rp_id)` and
`clientData.origin == expected_origin`, an assertion created for a sibling or
phishing RP can be replayed!
Fix: strictly verify `rpIdHash`, `origin`, `type == "webauthn.get"`, and `UP` bit.

Primitive : auth webauthn fido2 rpid origin confusion
Technique : C1322: WebAuthn / FIDO2 Missing `rpIdHash` & `origin` Verification Bypass
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1322_auth_webauthn_fido2_rpid_origin_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def verify_webauthn_vuln(assertion: dict, expected_challenge: str, key: bytes) -> bool:
    sig_ok = hmac.compare_digest(
        assertion["sig"],
        hmac.new(key, assertion["authData"] + assertion["clientDataHash"], hashlib.sha256).digest(),
    )
    return sig_ok and assertion["clientData"]["challenge"] == expected_challenge


def verify_webauthn_strict(assertion: dict, expected_challenge: str, expected_rp: str, expected_origin: str, key: bytes) -> bool:
    if not verify_webauthn_vuln(assertion, expected_challenge, key):
        return False
    expected_rpid_hash = hashlib.sha256(expected_rp.encode()).digest()
    if not hmac.compare_digest(assertion["authData"][:32], expected_rpid_hash):
        return False
    flags = assertion["authData"][32]
    if not (flags & 0x01):  # User Present (UP) bit
        return False
    return assertion["clientData"]["origin"] == expected_origin


def main():
    key = b"authenticator-cred-key-32bytes!!"
    challenge = "nonce-628"
    # Assertion minted for attacker.example, replayed to bank.example
    evil_rpid_hash = hashlib.sha256(b"attacker.example").digest()
    auth_data = evil_rpid_hash + bytes([0x01]) + (1).to_bytes(4, "big")
    client_data = {"type": "webauthn.get", "challenge": challenge, "origin": "https://attacker.example"}
    cd_hash = hashlib.sha256(str(client_data).encode()).digest()
    sig = hmac.new(key, auth_data + cd_hash, hashlib.sha256).digest()
    assertion = {"authData": auth_data, "clientData": client_data, "clientDataHash": cd_hash, "sig": sig}

    assert verify_webauthn_vuln(assertion, challenge, key)  # Phishing-origin assertion accepted!
    assert not verify_webauthn_strict(assertion, challenge, "bank.example", "https://bank.example", key)

    print(
        "c1322_auth_webauthn_fido2_rpid_origin_confusion: phishing-origin assertion bypassed challenge-only "
        "verifier; strict rpIdHash+origin+UP check rejects PASS"
    )
    return {"challenge": "C1012", "status": "PASS"}


if __name__ == "__main__":
    main()
