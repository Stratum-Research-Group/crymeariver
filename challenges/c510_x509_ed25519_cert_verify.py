#!/usr/bin/env python3
"""
C510: X.509 v3 Ed25519 Self-Signed Certificate Verification & TBS Tamper Check
==============================================================================
Generates 10 self-signed X.509 v3 certificates with Ed25519 keys and verifies:
- `10/10` certificates pass signature verification against their own public key.
- `0/10` 1-bit tampered TBS-certificate payloads pass signature verification.

Primitive : x509 ed25519 cert verify
Technique : C510: X.509 v3 Ed25519 Self-Signed Certificate Verification & TBS Tamper Check
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c510_x509_ed25519_cert_verify.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from datetime import datetime, timedelta, timezone
from cryptography import x509
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.x509.oid import NameOID


def main():
    trials = 10
    valid_ok = 0
    tamper_bypass = 0
    now = datetime.now(timezone.utc)

    for i in range(trials):
        priv = ed25519.Ed25519PrivateKey.generate()
        pub = priv.public_key()
        subj = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, f"c136-node-{i:02d}.local")])
        cert = (
            x509.CertificateBuilder()
            .subject_name(subj)
            .issuer_name(subj)
            .public_key(pub)
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - timedelta(minutes=1))
            .not_valid_after(now + timedelta(days=1))
            .sign(priv, algorithm=None)
        )

        pub.verify(cert.signature, cert.tbs_certificate_bytes)
        valid_ok += 1

        tbs = cert.tbs_certificate_bytes
        bad_tbs = bytes([tbs[0] ^ 0x01]) + tbs[1:]
        try:
            pub.verify(cert.signature, bad_tbs)
            tamper_bypass += 1
        except Exception:
            pass

    print(
        f"c510_x509_ed25519_cert_verify: valid={valid_ok}/{trials}, "
        f"tbs_tamper_bypass={tamper_bypass}/{trials}"
    )
    assert valid_ok == trials
    assert tamper_bypass == 0
    return {"valid_ok": valid_ok, "tamper_bypass": tamper_bypass}


if __name__ == "__main__":
    main()
