#!/usr/bin/env python3
"""
C1298: WebAuthn / FIDO2 Missing `rpIdHash` Verification Phishing
===============================================================
Vulnerable behavior:
  A WebAuthn / FIDO2 authenticator signs `authData || SHA256(clientDataJSON)`
  where `authData[:32] = SHA256(rpId)` and `authData[32]` holds the flags
  byte (`UP = 0x01`). If a Relying Party (`bank.example`) verifies the
  assertion signature but forgets to check `authData[:32] == SHA256("bank.example")`,
  an assertion legitimately signed for `evil.example` (or with `UP=0`) is
  accepted by `bank.example`, defeating FIDO2's origin-bound phishing resistance.

Fix:
  Strictly verify `hmac.compare_digest(authData[:32], SHA256(expected_rp_id))`
  and `bool(authData[32] & 0x01)` (User Present) alongside the signature.

Primitive : webauthn fido2 missing rp id hash phishing
Technique : C1298: WebAuthn / FIDO2 Missing `rpIdHash` Verification Phishing
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1298_webauthn_fido2_missing_rp_id_hash_phishing.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def make_assertion(cred_key: bytes, rp_id: str, flags: int, challenge: bytes) -> tuple[bytes, bytes, bytes]:
    rp_hash = hashlib.sha256(rp_id.encode()).digest()
    auth_data = rp_hash + bytes([flags]) + (1).to_bytes(4, "big")
    client_data_hash = hashlib.sha256(challenge).digest()
    sig = hmac.new(cred_key, auth_data + client_data_hash, hashlib.sha256).digest()
    return auth_data, client_data_hash, sig


def verify_webauthn_vulnerable(cred_key: bytes, auth_data: bytes, client_data_hash: bytes, sig: bytes) -> bool:
    # Bug: checks signature only, omits rpIdHash and UP flag!
    expected = hmac.new(cred_key, auth_data + client_data_hash, hashlib.sha256).digest()
    return hmac.compare_digest(expected, sig)


def verify_webauthn_fixed(
    cred_key: bytes, expected_rp_id: str, auth_data: bytes, client_data_hash: bytes, sig: bytes
) -> bool:
    if len(auth_data) < 37:
        return False
    expected_rp_hash = hashlib.sha256(expected_rp_id.encode()).digest()
    if not hmac.compare_digest(auth_data[:32], expected_rp_hash):
        return False
    if not (auth_data[32] & 0x01):  # UP flag required
        return False
    expected = hmac.new(cred_key, auth_data + client_data_hash, hashlib.sha256).digest()
    return hmac.compare_digest(expected, sig)


def main():
    rng = seeded_rng(425)
    cred_key = rng.randbytes(32)
    challenge = rng.randbytes(32)

    # Phishing assertion signed for evil.example
    auth_evil, cdh, sig_evil = make_assertion(cred_key, "evil.example", 0x01, challenge)
    assert verify_webauthn_vulnerable(cred_key, auth_evil, cdh, sig_evil)
    assert not verify_webauthn_fixed(cred_key, "bank.example", auth_evil, cdh, sig_evil)

    # Legitimate assertion for bank.example passes
    auth_bank, cdh, sig_bank = make_assertion(cred_key, "bank.example", 0x01, challenge)
    assert verify_webauthn_fixed(cred_key, "bank.example", auth_bank, cdh, sig_bank)

    print("c1298_webauthn_fido2_missing_rp_id_hash_phishing: evil.example assertion accepted without rpIdHash check, strict rpIdHash+UP fix rejects PASS")
    return {"phishing_accepted_vuln": True, "rejected_fixed": True}


if __name__ == "__main__":
    main()
