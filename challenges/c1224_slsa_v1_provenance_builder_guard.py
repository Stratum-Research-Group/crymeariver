#!/usr/bin/env python3
"""
C1224 [MODEL]: SLSA v1.0 Provenance Builder-ID & Artifact-Digest Verification Guard.
Verifies builder.id allowlisting and exact SHA-256 subject digest match.

Primitive : slsa v1 provenance builder guard
Technique : C1224 [MODEL]: SLSA v1.0 Provenance Builder-ID & Artifact-Digest Verification Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1224_slsa_v1_provenance_builder_guard.py
Control   : see negative-control assertion in main()
"""

import hmac

KIND = "model"


def verify_slsa_provenance(
    builder_id: str,
    allowed_builders: set[str],
    subject_sha256: str,
    artifact_sha256: str,
) -> bool:
    return builder_id in allowed_builders and hmac.compare_digest(subject_sha256, artifact_sha256)


def main() -> None:
    builders = {"https://github.com/slsa-framework/slsa-github-generator/.github/workflows/generator_generic_slsa3.yml"}
    b_ok = next(iter(builders))
    assert verify_slsa_provenance(b_ok, builders, "abcd" * 16, "abcd" * 16)
    assert not verify_slsa_provenance("https://evil.example/builder", builders, "abcd" * 16, "abcd" * 16)
    assert not verify_slsa_provenance(b_ok, builders, "abcd" * 16, "0000" * 16)
    print("C1224 SLSA v1.0 Provenance Builder & Digest Guard: verified PASS")


if __name__ == "__main__":
    main()
