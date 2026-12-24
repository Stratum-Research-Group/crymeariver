#!/usr/bin/env python3
"""
C1186: OCSP Soft-Fail Revocation Bypass vs. TLS Must-Staple
==========================================================
When a client treats a missing/blocked OCSP response as valid (soft-fail), a
MitM presenting a revoked certificate simply drops OCSP traffic; TLS
Must-Staple (RFC 7633) hard-fails whenever a valid stapled response is absent.

Primitive : ocsp stapling must staple soft fail
Technique : C1186: OCSP Soft-Fail Revocation Bypass vs. TLS Must-Staple
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1186_ocsp_stapling_must_staple_soft_fail.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_soft_fail(cert_valid_sig: bool, ocsp_resp: str | None) -> bool:
    return cert_valid_sig and ocsp_resp != "revoked"


def verify_must_staple(cert_valid_sig: bool, ocsp_resp: str | None) -> bool:
    return cert_valid_sig and ocsp_resp == "good"


def main():
    # MitM drops OCSP response for a revoked cert -> ocsp_resp is None
    assert verify_soft_fail(True, None) is True
    assert verify_must_staple(True, None) is False
    assert verify_must_staple(True, "good") is True
    print("c1186_ocsp_stapling_must_staple_soft_fail: dropped OCSP bypassed soft-fail; Must-Staple hard-fails PASS")
    return {"challenge": "C876", "status": "PASS"}


if __name__ == "__main__":
    main()
