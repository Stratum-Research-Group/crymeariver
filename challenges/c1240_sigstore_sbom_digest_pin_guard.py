#!/usr/bin/env python3
"""
C1240 [MODEL]: Sigstore SBOM Attestation Digest-Pinning Guard.
Verifies SPDX/CycloneDX SBOM subject SHA-256 matches the deployed artifact.

Primitive : sigstore sbom digest pin guard
Technique : C1240 [MODEL]: Sigstore SBOM Attestation Digest-Pinning Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1240_sigstore_sbom_digest_pin_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_sbom_digest(sbom_sha256: str, artifact_sha256: str) -> bool:
    return len(sbom_sha256) == 64 and hmac.compare_digest(sbom_sha256, artifact_sha256)


def main() -> None:
    d = "a" * 64
    assert verify_sbom_digest(d, d)
    assert not verify_sbom_digest("b" * 64, d)
    print("C1240 Sigstore SBOM Digest-Pinning Guard: verified PASS")


if __name__ == "__main__":
    main()
