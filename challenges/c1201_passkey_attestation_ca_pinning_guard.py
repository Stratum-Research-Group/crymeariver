#!/usr/bin/env python3
"""
C1201 [MODEL]: Passkey / FIDO2 MDS Attestation Root-CA & AAGUID Policy Guard.
Verifies that authenticator attestation certificates chain to an allowlisted
FIDO MDS root CA and match an approved AAGUID.

Primitive : passkey attestation ca pinning guard
Technique : C1201 [MODEL]: Passkey / FIDO2 MDS Attestation Root-CA & AAGUID Policy Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1201_passkey_attestation_ca_pinning_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_fido_attestation_policy(
    aaguid: str,
    root_ca_fp: str,
    allowed_aaguids: set[str],
    trusted_roots: set[str],
) -> bool:
    return aaguid in allowed_aaguids and root_ca_fp in trusted_roots


def main() -> None:
    aaguids = {"f8a011f3-8c0a-4d15-8006-17111f9edc7d"}
    roots = {"sha256:trusted-fido-mds-root"}
    assert verify_fido_attestation_policy("f8a011f3-8c0a-4d15-8006-17111f9edc7d", "sha256:trusted-fido-mds-root", aaguids, roots)
    assert not verify_fido_attestation_policy("00000000-0000-0000-0000-000000000000", "sha256:trusted-fido-mds-root", aaguids, roots)
    assert not verify_fido_attestation_policy("f8a011f3-8c0a-4d15-8006-17111f9edc7d", "sha256:rogue-ca", aaguids, roots)
    print("C1201 Passkey FIDO2 MDS Attestation Policy Guard: verified PASS")


if __name__ == "__main__":
    main()
