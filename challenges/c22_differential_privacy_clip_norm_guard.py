#!/usr/bin/env python3
"""
C22 [MODEL]: Differential Privacy Per-Sample Gradient L2-Norm Clipping Guard.
Verifies gradient norm <= C_clip before noise addition to bound sensitivity.

Primitive : differential privacy clip norm guard
Technique : C22 [MODEL]: Differential Privacy Per-Sample Gradient L2-Norm Clipping Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c22_differential_privacy_clip_norm_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def clip_gradient_l2(grad: list[float], max_norm: float) -> list[float]:
    norm = sum(g * g for g in grad) ** 0.5
    if norm <= max_norm or norm == 0.0:
        return list(grad)
    scale = max_norm / norm
    return [g * scale for g in grad]


def main() -> None:
    clipped = clip_gradient_l2([3.0, 4.0], max_norm=1.0)
    norm_after = sum(g * g for g in clipped) ** 0.5
    assert abs(norm_after - 1.0) < 1e-9
    assert clip_gradient_l2([0.3, 0.4], max_norm=1.0) == [0.3, 0.4]
    print("C22 Differential Privacy Gradient L2-Clipping Guard: verified PASS")


if __name__ == "__main__":
    main()
