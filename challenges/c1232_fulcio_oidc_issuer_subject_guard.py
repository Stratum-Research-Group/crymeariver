#!/usr/bin/env python3
"""
C1232 [MODEL]: Sigstore Fulcio OIDC `issuer` & `subject` SAN Pinning Guard.
Verifies exact OIDC issuer and SAN identity match on Fulcio code-signing certs.

Primitive : fulcio oidc issuer subject guard
Technique : C1232 [MODEL]: Sigstore Fulcio OIDC `issuer` & `subject` SAN Pinning Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1232_fulcio_oidc_issuer_subject_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_fulcio_san(issuer: str, expected_issuer: str, san: str, expected_san: str) -> bool:
    return issuer == expected_issuer and san == expected_san


def main() -> None:
    iss = "https://token.actions.githubusercontent.com"
    san = "https://github.com/org/repo/.github/workflows/release.yml@refs/tags/v1"
    assert verify_fulcio_san(iss, iss, san, san)
    assert not verify_fulcio_san("https://evil.example", iss, san, san)
    assert not verify_fulcio_san(iss, iss, "https://github.com/evil/repo", san)
    print("C1232 Fulcio OIDC Issuer & SAN Pinning Guard: verified PASS")


if __name__ == "__main__":
    main()
