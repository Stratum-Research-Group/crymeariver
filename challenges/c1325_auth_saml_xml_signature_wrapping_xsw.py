#!/usr/bin/env python3
"""
C1325: SAML 2.0 XML Signature Wrapping (XSW) Assertion-Identity Confusion
========================================================================
In SAML 2.0 XML Signature Wrapping (XSW), a vulnerable Service Provider verifies
the XML digital signature over the `<Assertion id="orig">` referenced by
`Signature.Reference`, but then extracts the user identity from the *first*
`<Assertion>` element in document order—allowing an attacker to prepend an
unsigned forged `<Assertion user="admin">` while keeping the valid signature!
Fix: extract claims strictly from the exact DOM node whose bytes were verified.

Primitive : auth saml xml signature wrapping xsw
Technique : C1325: SAML 2.0 XML Signature Wrapping (XSW) Assertion-Identity Confusion
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1325_auth_saml_xml_signature_wrapping_xsw.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def sign_node(node: dict, key: bytes) -> bytes:
    return hmac.new(key, f"{node['id']}|{node['user']}".encode(), hashlib.sha256).digest()


def sp_login_vuln(doc: dict, key: bytes) -> str | None:
    # Verifies signature on referenced ID, but returns doc["assertions"][0]["user"]!
    ref_id = doc["sig"]["ref_id"]
    target = next((a for a in doc["assertions"] if a["id"] == ref_id), None)
    if target is None or not hmac.compare_digest(doc["sig"]["mac"], sign_node(target, key)):
        return None
    return doc["assertions"][0]["user"]


def sp_login_fixed(doc: dict, key: bytes) -> str | None:
    ref_id = doc["sig"]["ref_id"]
    matches = [a for a in doc["assertions"] if a["id"] == ref_id]
    if len(matches) != 1:
        return None
    verified_node = matches[0]
    if not hmac.compare_digest(doc["sig"]["mac"], sign_node(verified_node, key)):
        return None
    return verified_node["user"]


def main():
    idp_key = b"idp-saml-signing-key-32bytes!!!!"
    legit_assertion = {"id": "id-alice-1", "user": "alice"}
    evil_assertion = {"id": "id-evil-0", "user": "admin"}

    # XSW payload: attacker prepends unsigned admin assertion before signed alice assertion
    xsw_doc = {
        "assertions": [evil_assertion, legit_assertion],
        "sig": {"ref_id": "id-alice-1", "mac": sign_node(legit_assertion, idp_key)},
    }

    assert sp_login_vuln(xsw_doc, idp_key) == "admin"  # XSW privilege escalation!
    assert sp_login_fixed(xsw_doc, idp_key) == "alice"  # Reads only the verified node!

    print(
        "c1325_auth_saml_xml_signature_wrapping_xsw: prepended unsigned admin assertion escalated "
        "in XSW-vulnerable SP; DOM-node-bound verifier returns alice PASS"
    )
    return {"challenge": "C1015", "status": "PASS"}


if __name__ == "__main__":
    main()
