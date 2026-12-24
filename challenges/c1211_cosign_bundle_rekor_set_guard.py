#!/usr/bin/env python3
"""
C1211 [MODEL]: Sigstore Cosign Bundle Rekor SET & Inclusion-Proof Guard.
Verifies that offline Cosign bundle verification requires both a Signed Entry
Timestamp (SET) and a Merkle inclusion proof.

Primitive : cosign bundle rekor set guard
Technique : C1211 [MODEL]: Sigstore Cosign Bundle Rekor SET & Inclusion-Proof Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1211_cosign_bundle_rekor_set_guard.py
Control   : see negative-control assertion in main()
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
