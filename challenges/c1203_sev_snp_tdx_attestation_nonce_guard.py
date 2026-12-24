#!/usr/bin/env python3
"""
C1203 [MODEL]: SEV-SNP / TDX Attestation Report-Data Nonce Freshness Guard.
Verifies single-use challenge nonce binding in TEE attestation `report_data`
to prevent stale quote replay across sessions.

Primitive : sev snp tdx attestation nonce guard
Technique : C1203 [MODEL]: SEV-SNP / TDX Attestation Report-Data Nonce Freshness Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1203_sev_snp_tdx_attestation_nonce_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class TEEQuoteVerifier:
    def __init__(self) -> None:
        self.used_nonces: set[bytes] = set()

    def verify_report_data(self, report_data: bytes, expected_nonce: bytes) -> bool:
        if len(expected_nonce) < 16 or expected_nonce in self.used_nonces:
            return False
        if report_data != expected_nonce:
            return False
        self.used_nonces.add(expected_nonce)
        return True


def main() -> None:
    v = TEEQuoteVerifier()
    n1 = b"\xaa" * 32
    assert v.verify_report_data(n1, n1)
    assert not v.verify_report_data(n1, n1)
    assert not v.verify_report_data(b"\xbb" * 32, b"\xcc" * 32)
    print("C1203 SEV-SNP/TDX Attestation Nonce Freshness Guard: verified PASS")


if __name__ == "__main__":
    main()
