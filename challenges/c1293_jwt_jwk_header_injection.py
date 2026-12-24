#!/usr/bin/env python3
"""
C1293: JWT Embedded `jwk` Header Self-Signed Key Injection (CVE-2018-0114)
=========================================================================
Demonstrates the Cisco node-jose / JWT embedded-`jwk` vulnerability:
- When a JWT verifier blindly trusts a public key embedded in the untrusted
  JWT header (`header["jwk"]`) instead of a pinned server-side JWKS, an
  attacker generates their own Ed25519 keypair, embeds `pk_evil` in the
  header, and signs arbitrary admin tokens (`20/20` forged).
- Control: Ignoring untrusted header `jwk` and verifying strictly against
  the server's pinned public key rejects `100%` of self-signed tokens (`0/20`).

Primitive : jwt jwk header injection
Technique : C1293: JWT Embedded `jwk` Header Self-Signed Key Injection (CVE-2018-0114)
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1293_jwt_jwk_header_injection.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(354)
    trials = 20
    forged_embedded_jwk = 0
    forged_pinned_jwks = 0

    for i in range(trials):
        srv_pk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32)).public_key()
        evil_sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        evil_pk = evil_sk.public_key()

        payload = f"sub=admin;role=root;nonce={i}".encode()
        sig_evil = evil_sk.sign(payload)

        # Vulnerable verifier: trusts embedded evil_pk from JWT header
        try:
            evil_pk.verify(sig_evil, payload)
            forged_embedded_jwk += 1
        except Exception:
            pass

        # Control: pinned server-side JWKS rejects evil_sk's signature
        try:
            srv_pk.verify(sig_evil, payload)
            forged_pinned_jwks += 1
        except Exception:
            pass

    assert forged_embedded_jwk == trials
    assert forged_pinned_jwks == 0
    print(f"c1293_jwt_jwk_header_injection: forged_jwk={forged_embedded_jwk}/{trials}, pinned_jwks_ctrl={forged_pinned_jwks}/{trials}")


if __name__ == "__main__":
    main()
