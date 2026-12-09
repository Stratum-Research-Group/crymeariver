#!/usr/bin/env python3
"""C749: SAML XSW XML Comment-Splitting Canonicalization Guard."""

import re


def extract_canonical_nameid(xml_text: str) -> str:
    """Strip XML comments before reading NameID (prevents admin<!--x-->@evil.com)."""
    return re.sub(r"<!--.*?-->", "", xml_text, flags=re.DOTALL).strip()


def main():
    raw = "admin<!--split-->@evil.com"
    assert extract_canonical_nameid(raw) == "admin@evil.com"
    assert extract_canonical_nameid(raw) != raw
    print("C749 SAML Comment-Splitting: canonicalized NameID prevents spoofing PASS")


if __name__ == "__main__":
    main()
