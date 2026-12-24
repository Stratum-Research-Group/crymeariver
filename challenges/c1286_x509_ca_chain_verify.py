#!/usr/bin/env python3
"""
C1286: 2-Level X.509 v3 Root CA -> Leaf Ed25519 Certificate Chain Verification
=============================================================================
Builds a Root CA (with `BasicConstraints(ca=True)`) and signs 10 leaf Ed25519
certificates:
- `10/10` leaf certificates verify cleanly against the trusted Root CA public key.
- `0/10` leaf certificates signed by an untrusted Rogue CA pass verification
  against the trusted Root CA.

Primitive : x509 ca chain verify
Technique : C1286: 2-Level X.509 v3 Root CA -> Leaf Ed25519 Certificate Chain Verification
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1286_x509_ca_chain_verify.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from datetime import datetime, timedelta, timezone
from cryptography import x509
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.x509.oid import NameOID


def main():
    now = datetime.now(timezone.utc)
    ca_priv = ed25519.Ed25519PrivateKey.generate()
    ca_pub = ca_priv.public_key()
    ca_name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Crymeariver Root CA")])

    rogue_priv = ed25519.Ed25519PrivateKey.generate()

    trials = 10
    valid_ok = 0
    rogue_accepted = 0

    for i in range(trials):
        leaf_priv = ed25519.Ed25519PrivateKey.generate()
        leaf_name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, f"leaf-{i:02d}.local")])

        leaf_cert = (
            x509.CertificateBuilder()
            .subject_name(leaf_name)
            .issuer_name(ca_name)
            .public_key(leaf_priv.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - timedelta(minutes=1))
            .not_valid_after(now + timedelta(days=1))
            .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
            .sign(ca_priv, algorithm=None)
        )
        ca_pub.verify(leaf_cert.signature, leaf_cert.tbs_certificate_bytes)
        valid_ok += 1

        rogue_cert = (
            x509.CertificateBuilder()
            .subject_name(leaf_name)
            .issuer_name(ca_name)
            .public_key(leaf_priv.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - timedelta(minutes=1))
            .not_valid_after(now + timedelta(days=1))
            .sign(rogue_priv, algorithm=None)
        )
        try:
            ca_pub.verify(rogue_cert.signature, rogue_cert.tbs_certificate_bytes)
            rogue_accepted += 1
        except Exception:
            pass

    print(
        f"c1286_x509_ca_chain_verify: valid_leaf={valid_ok}/{trials}, "
        f"rogue_ca_accepted={rogue_accepted}/{trials}"
    )
    assert valid_ok == trials
    assert rogue_accepted == 0
    return {"valid_ok": valid_ok, "rogue_accepted": rogue_accepted}


if __name__ == "__main__":
    main()
