#!/usr/bin/env python3
"""
C1300: SAML / XML-DSig Signature Wrapping (XSW) Reference-ID Confusion
=====================================================================
Vulnerable behavior:
  An XML-DSig / SAML verifier validates `<Signature>` over the `<Assertion>`
  matching `<Reference URI="#id_orig">`, while the downstream application
  reads the *first* `<Assertion>` in document order. An attacker wraps a
  spoofed `<Assertion ID="id_evil" role="admin">` ahead of the legitimately
  signed `<Assertion ID="id_orig" role="user">`, passing signature
  verification while escalating privileges to `admin`.

Fix:
  Return and consume ONLY the exact signed `<Assertion>` element whose
  `ID` matches the verified `<Reference URI>` and reject documents with
  multiple/unverified assertions or duplicate IDs.

Primitive : saml xml signature wrapping xsw
Technique : C1300: SAML / XML-DSig Signature Wrapping (XSW) Reference-ID Confusion
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1300_saml_xml_signature_wrapping_xsw.py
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


def sign_assertion(idp_key: bytes, assertion: dict[str, str]) -> bytes:
    body = f"{assertion['id']}|{assertion['user']}|{assertion['role']}".encode()
    return hmac.new(idp_key, body, hashlib.sha256).digest()


def verify_xsw_vulnerable(idp_key: bytes, doc: dict) -> str | None:
    ref_id = doc["sig_ref_id"]
    target = next((a for a in doc["assertions"] if a["id"] == ref_id), None)
    if target is None or not hmac.compare_digest(sign_assertion(idp_key, target), doc["sig"]):
        return None
    # Bug: returns role from the FIRST assertion in document order, not `target`!
    return doc["assertions"][0]["role"]


def verify_xsw_fixed(idp_key: bytes, doc: dict) -> str | None:
    ids = [a["id"] for a in doc["assertions"]]
    if len(ids) != 1 or len(set(ids)) != len(ids):
        return None  # Reject wrapped / multiple assertions
    target = doc["assertions"][0]
    if target["id"] != doc["sig_ref_id"]:
        return None
    if not hmac.compare_digest(sign_assertion(idp_key, target), doc["sig"]):
        return None
    return target["role"]


def main():
    rng = seeded_rng(448)
    idp_key = rng.randbytes(32)
    legit = {"id": "id_orig", "user": "alice", "role": "user"}
    sig = sign_assertion(idp_key, legit)

    # Attack (XSW): prepend spoofed admin assertion ahead of signed user assertion
    evil = {"id": "id_evil", "user": "alice", "role": "admin"}
    wrapped_doc = {"assertions": [evil, legit], "sig_ref_id": "id_orig", "sig": sig}

    assert verify_xsw_vulnerable(idp_key, wrapped_doc) == "admin"
    assert verify_xsw_fixed(idp_key, wrapped_doc) is None

    # Clean document passes fixed verifier with role="user"
    clean_doc = {"assertions": [legit], "sig_ref_id": "id_orig", "sig": sig}
    assert verify_xsw_fixed(idp_key, clean_doc) == "user"

    print("c1300_saml_xml_signature_wrapping_xsw: XSW prepended admin assertion bypassed doc-order consumer, strict single-ref fix rejects PASS")
    return {"xsw_escalated_vuln": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
