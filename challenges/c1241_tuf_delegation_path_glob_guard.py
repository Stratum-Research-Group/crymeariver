#!/usr/bin/env python3
"""
C1241 [MODEL]: TUF Delegation Path-Pattern & Threshold-Role Guard.
Verifies delegated target path matches allowed prefix and threshold >= 2.

Primitive : tuf delegation path glob guard
Technique : C1241 [MODEL]: TUF Delegation Path-Pattern & Threshold-Role Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1241_tuf_delegation_path_glob_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_tuf_delegation(target_path: str, allowed_prefix: str, sigs: int, threshold: int) -> bool:
    return target_path.startswith(allowed_prefix) and sigs >= threshold >= 2


def main() -> None:
    assert verify_tuf_delegation("wheels/pkg-1.0.whl", "wheels/", sigs=2, threshold=2)
    assert not verify_tuf_delegation("../etc/passwd", "wheels/", sigs=2, threshold=2)
    assert not verify_tuf_delegation("wheels/pkg-1.0.whl", "wheels/", sigs=1, threshold=2)
    print("C1241 TUF Delegation Path & Threshold Guard: verified PASS")


if __name__ == "__main__":
    main()
