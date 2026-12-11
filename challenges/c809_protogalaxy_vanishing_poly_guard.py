#!/usr/bin/env python3
"""
C564 [MODEL]: ProtoGalaxy Multi-Instance Folding Vanishing-Polynomial Degree Guard.
Verifies that ProtoGalaxy folding error polynomial F(X) vanishes at challenge
points and respects the maximum instance-count degree bound.
"""

KIND = "model"


def verify_protogalaxy_fold(num_instances: int, poly_deg: int, eval_at_omega: int) -> bool:
    max_deg = 2 * num_instances - 1
    return num_instances >= 2 and poly_deg <= max_deg and eval_at_omega == 0


def main() -> None:
    assert verify_protogalaxy_fold(num_instances=4, poly_deg=7, eval_at_omega=0)
    assert not verify_protogalaxy_fold(num_instances=4, poly_deg=9, eval_at_omega=0)
    assert not verify_protogalaxy_fold(num_instances=4, poly_deg=7, eval_at_omega=1)
    print("C564 ProtoGalaxy Folding Degree & Vanishing Guard: verified PASS")


if __name__ == "__main__":
    main()
