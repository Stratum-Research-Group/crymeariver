#!/usr/bin/env python3
"""
C1361: WebAuthn / Passkey Missing `rpIdHash` & `origin` Phishing Relay Attack
============================================================================
Demonstrates why FIDO2/WebAuthn Relying Parties MUST validate `rpIdHash` and
`clientData.origin` in addition to the authenticator signature:
- When a verifier checks only the Ed25519 signature over `authData || H(clientData)`
  without verifying `authData[:32] == SHA256("bank.example")`, a phishing site
  (`evil.example`) relays a valid assertion signed for `evil.example` and
  authenticates on `bank.example` (`20/20` relayed).
- Control: Strict `rpIdHash` + `origin` + `UP/UV` flag validation rejects
  `100%` of cross-origin relays (`0/20`).

Primitive : webauthn rpid relay
Technique : C1361: WebAuthn / Passkey Missing `rpIdHash` & `origin` Phishing Relay Attack
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1361_webauthn_rpid_relay.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
import hmac
import json
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def verify_webauthn(pk, auth_data: bytes, client_json: bytes, sig: bytes, expected_rp: str, *, check_rp: bool) -> bool:
    c_hash = hashlib.sha256(client_json).digest()
    try:
        pk.verify(sig, auth_data + c_hash)
    except Exception:
        return False
    if not check_rp:
        return True
    rp_ok = hmac.compare_digest(auth_data[:32], hashlib.sha256(expected_rp.encode()).digest())
    cd = json.loads(client_json.decode())
    origin_ok = cd.get("origin") == f"https://{expected_rp}"
    flags_ok = (auth_data[32] & 0x05) == 0x05  # UP + UV
    return rp_ok and origin_ok and flags_ok


def main():
    rng = seeded_rng(307)
    trials = 20
    relayed_buggy = 0
    relayed_strict = 0

    for i in range(trials):
        sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        pk = sk.public_key()
        # Victim signs assertion for phishing origin "evil.example"
        auth_data = hashlib.sha256(b"evil.example").digest() + b"\x05" + i.to_bytes(4, "big")
        client_json = json.dumps({"type": "webauthn.get", "origin": "https://evil.example", "challenge": f"ch-{i}"}).encode()
        sig = sk.sign(auth_data + hashlib.sha256(client_json).digest())

        if verify_webauthn(pk, auth_data, client_json, sig, "bank.example", check_rp=False):
            relayed_buggy += 1
        if verify_webauthn(pk, auth_data, client_json, sig, "bank.example", check_rp=True):
            relayed_strict += 1

    assert relayed_buggy == trials
    assert relayed_strict == 0
    print(f"c1361_webauthn_rpid_relay: relayed_buggy={relayed_buggy}/{trials}, strict_rpid_ctrl={relayed_strict}/{trials}")


if __name__ == "__main__":
    main()
