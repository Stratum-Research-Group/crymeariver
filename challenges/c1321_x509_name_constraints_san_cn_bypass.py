#!/usr/bin/env python3
"""
C1321: X.509 Name Constraints Bypass via CN-Only / SAN Confusion
===============================================================
If a TLS/X.509 verifier checks Name Constraints only against the legacy Subject
Common Name (CN) and ignores Subject Alternative Name (SAN) dNSName entries, a
constrained intermediate CA (permitted only for `.corp.internal`) can issue a
cert with `CN=app.corp.internal` and `SAN=DNS:bank.example.com` that passes
constraint checks yet matches `bank.example.com`.
Fix: per RFC 5280 Section 4.2.1.10, validate EVERY SAN dNSName against all
permitted/excluded Name Constraints (and ignore CN when SAN is present).

Primitive : x509 name constraints san cn bypass
Technique : C1321: X.509 Name Constraints Bypass via CN-Only / SAN Confusion
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1321_x509_name_constraints_san_cn_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def matches_subtree(host: str, suffix: str) -> bool:
    return host == suffix.lstrip(".") or host.endswith(suffix)


def verify_cert_vuln(cert: dict, permitted_suffix: str) -> bool:
    # Bug: only checks CN against Name Constraints!
    return matches_subtree(cert["cn"], permitted_suffix)


def verify_cert_rfc5280(cert: dict, permitted_suffix: str) -> bool:
    sans = cert.get("san_dns", [])
    names_to_check = sans if sans else [cert["cn"]]
    return all(matches_subtree(name, permitted_suffix) for name in names_to_check)


def main():
    permitted = ".corp.internal"
    rogue_cert = {
        "cn": "app.corp.internal",
        "san_dns": ["app.corp.internal", "bank.example.com"],
    }
    valid_cert = {
        "cn": "app.corp.internal",
        "san_dns": ["app.corp.internal", "api.corp.internal"],
    }

    assert verify_cert_vuln(rogue_cert, permitted)  # Bypassed Name Constraints!
    assert not verify_cert_rfc5280(rogue_cert, permitted)  # RFC 5280 rejects!
    assert verify_cert_rfc5280(valid_cert, permitted)

    print(
        "c1321_x509_name_constraints_san_cn_bypass: rogue SAN=bank.example.com bypassed CN-only "
        "Name Constraints; RFC 5280 SAN-first check rejects PASS"
    )
    return {"challenge": "C1011", "status": "PASS"}


if __name__ == "__main__":
    main()
