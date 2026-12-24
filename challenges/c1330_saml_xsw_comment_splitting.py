#!/usr/bin/env python3
"""
C1330 [MODEL]: SAML 2.0 XML Comment-Truncation (CVE-2017-11427) Canonicalization Guard.
Demonstrates the Duo/SAML NameID XML comment-splitting differential using Python's
xml.dom.minidom (where naive firstChild.data truncates at an embedded XML comment
node) versus xml.etree.ElementTree canonical text concatenation across comments.

Primitive : saml xsw comment splitting
Technique : C1330 [MODEL]: SAML 2.0 XML Comment-Truncation (CVE-2017-11427) Canonicalization Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1330_saml_xsw_comment_splitting.py
Control   : see negative-control assertion in main()
"""

import xml.dom.minidom as minidom
import xml.etree.ElementTree as ET

KIND = "model"

SAML_ASSERTION_XML = (
    '<Assertion xmlns="urn:oasis:names:tc:SAML:2.0:assertion">'
    "<Subject>"
    "<NameID>admin@corp.example<!--comment-split-->.attacker.invalid</NameID>"
    "</Subject>"
    "</Assertion>"
)


def extract_nameid_vulnerable_first_child(xml_doc: str) -> str:
    """Vulnerable DOM reader (CVE-2017-11427 class): reads only firstChild text node."""
    dom = minidom.parseString(xml_doc)
    name_el = dom.getElementsByTagName("NameID")[0]
    return name_el.firstChild.data


def extract_nameid_canonical_et(xml_doc: str) -> str:
    """Canonical ElementTree parser: merges text across comment boundaries."""
    root = ET.fromstring(xml_doc)
    ns = {"saml": "urn:oasis:names:tc:SAML:2.0:assertion"}
    el = root.find("./saml:Subject/saml:NameID", ns)
    assert el is not None and el.text is not None
    return "".join(el.itertext()).strip()


def main() -> None:
    vuln_id = extract_nameid_vulnerable_first_child(SAML_ASSERTION_XML)
    canon_id = extract_nameid_canonical_et(SAML_ASSERTION_XML)
    assert vuln_id == "admin@corp.example", "Vulnerable firstChild DOM read truncates at comment"
    assert canon_id == "admin@corp.example.attacker.invalid", "Canonical parser preserves full domain"
    assert vuln_id != canon_id
    print("C1330 SAML CVE-2017-11427 XML Comment-Splitting (minidom firstChild vs ElementTree): PASS")


if __name__ == "__main__":
    main()
