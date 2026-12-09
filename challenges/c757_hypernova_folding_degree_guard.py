#!/usr/bin/env python3
"""
C757 [MODEL]: HyperNova / Protostar Folding Cross-Term & Degree-Bound Guard.
Verifies that relaxed R1CS folding enforces the error-slack bound and rejects
oversized cross-term degree commitments.
"""

KIND = "model"


def verify_folding_step(u1: int, u2: int, r: int, err_norm: int, max_err: int, deg: int, max_deg: int) -> bool:
    if deg > max_deg or err_norm > max_err:
        return False
    u_folded = u1 + r * u2
    return u_folded >= 0


def main() -> None:
    assert verify_folding_step(1, 1, r=7, err_norm=4, max_err=16, deg=2, max_deg=3)
    assert not verify_folding_step(1, 1, r=7, err_norm=32, max_err=16, deg=2, max_deg=3)
    assert not verify_folding_step(1, 1, r=7, err_norm=4, max_err=16, deg=5, max_deg=3)
    print("C757 HyperNova Folding Degree & Error Guard: verified PASS")


if __name__ == "__main__":
    main()
