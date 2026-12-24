#!/usr/bin/env python3
"""
C1228 [MODEL]: Confidential Space OIDC `hwmodel` & `swname` Attestation Guard.
Verifies TEE hardware model, software name, and `secboot == True` claims.

Primitive : confidential space oidc hwmodel guard
Technique : C1228 [MODEL]: Confidential Space OIDC `hwmodel` & `swname` Attestation Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1228_confidential_space_oidc_hwmodel_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_confidential_space_claims(claims: dict) -> bool:
    return (
        claims.get("hwmodel") in {"GCP_AMD_SEV_SNP", "GCP_INTEL_TDX"}
        and claims.get("swname") == "CONFIDENTIAL_SPACE"
        and claims.get("secboot") is True
    )


def main() -> None:
    assert verify_confidential_space_claims({"hwmodel": "GCP_AMD_SEV_SNP", "swname": "CONFIDENTIAL_SPACE", "secboot": True})
    assert not verify_confidential_space_claims({"hwmodel": "QEMU_EMULATED", "swname": "CONFIDENTIAL_SPACE", "secboot": True})
    assert not verify_confidential_space_claims({"hwmodel": "GCP_INTEL_TDX", "swname": "CONFIDENTIAL_SPACE", "secboot": False})
    print("C1228 Confidential Space OIDC hwmodel/swname Guard: verified PASS")


if __name__ == "__main__":
    main()
