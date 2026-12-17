#!/usr/bin/env python3
"""
C1211 [MODEL]: Sigstore Cosign Bundle Rekor SET & Inclusion-Proof Guard.
Verifies that offline Cosign bundle verification requires both a Signed Entry
Timestamp (SET) and a Merkle inclusion proof.
"""

KIND = "model"


def verify_cosign_bundle(has_set: bool, has_inclusion_proof: bool, digest_match: bool) -> bool:
    return has_set and has_inclusion_proof and digest_match


def main() -> None:
    assert verify_cosign_bundle(True, True, True)
    assert not verify_cosign_bundle(True, False, True)
    assert not verify_cosign_bundle(False, True, True)
    print("C1211 Cosign Bundle Rekor SET & Inclusion Guard: verified PASS")


if __name__ == "__main__":
    main()
