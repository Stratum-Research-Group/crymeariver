#!/usr/bin/env python3
"""
C1363: SAML XML Signature Wrapping (XSW) — Signed-Element Detachment Bypass
==========================================================================
Demonstrates XML Signature Wrapping (Somorovsky et al. USENIX Security 2012):
- A buggy SAML SP verifies the Ed25519 signature over the assertion referenced
  by `ref_id = "legit"` (`user=alice`) but extracts the authenticated subject
  from the *first* assertion in the envelope (`id = "evil"`, `user=admin`),
  allowing privilege escalation without breaking the signature (`20/20`).
- Control: Extracting the subject strictly from the exact verified `ref_id`
  node rejects `100%` of XSW payloads (`0/20`).

Primitive : saml xsw signature wrapping
Technique : C1363: SAML XML Signature Wrapping (XSW) — Signed-Element Detachment Bypass
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1363_saml_xsw_signature_wrapping.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def parse_saml_buggy(pk, assertions: list[dict], sig_ref_id: str, sig: bytes) -> str | None:
    by_id = {a["id"]: a for a in assertions}
    if sig_ref_id not in by_id:
        return None
    try:
        pk.verify(sig, by_id[sig_ref_id]["body"].encode())
    except Exception:
        return None
    # Bug: returns subject from assertions[0] instead of by_id[sig_ref_id]!
    return assertions[0]["user"]


def parse_saml_strict(pk, assertions: list[dict], sig_ref_id: str, sig: bytes) -> str | None:
    by_id = {a["id"]: a for a in assertions}
    if sig_ref_id not in by_id or len(assertions) != 1:
        return None
    try:
        pk.verify(sig, by_id[sig_ref_id]["body"].encode())
    except Exception:
        return None
    return by_id[sig_ref_id]["user"]


def main():
    rng = seeded_rng(331)
    trials = 20
    escalated_buggy = 0
    escalated_strict = 0

    for i in range(trials):
        idp_sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        idp_pk = idp_sk.public_key()
        legit = {"id": f"legit-{i}", "user": "alice", "body": f"id=legit-{i};user=alice"}
        evil = {"id": f"evil-{i}", "user": "admin", "body": f"id=evil-{i};user=admin"}
        sig_legit = idp_sk.sign(legit["body"].encode())

        # XSW payload: prepend unsigned evil assertion before signed legit assertion
        xsw_assertions = [evil, legit]
        if parse_saml_buggy(idp_pk, xsw_assertions, legit["id"], sig_legit) == "admin":
            escalated_buggy += 1
        if parse_saml_strict(idp_pk, xsw_assertions, legit["id"], sig_legit) == "admin":
            escalated_strict += 1

    assert escalated_buggy == trials
    assert escalated_strict == 0
    print(f"c1363_saml_xsw_signature_wrapping: escalated_buggy={escalated_buggy}/{trials}, strict_ref_ctrl={escalated_strict}/{trials}")


if __name__ == "__main__":
    main()
