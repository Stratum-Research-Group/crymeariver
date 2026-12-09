#!/usr/bin/env python3
"""
C420: GGH / NTRUSign Parallelepiped Signature Transcript Leak (Nguyen-Regev)
============================================================================
Vulnerable behavior:
  When a lattice signature outputs short vectors uniformly inside the
  secret basis parallelepiped `P(B) = { u * B : u in [-1, 1]^2 }` without
  Gaussian rejection sampling, the sample covariance matrix
  `Cov(s) = (1/3) * B^T * B` directly leaks the Gram matrix of the secret
  basis `B` (its anisotropy / off-diagonal correlation), enabling Nguyen-Regev
  key recovery from transcripts alone.

Fix:
  Use spherical / isotropic Gaussian rejection sampling (Falcon / ML-DSA
  style) so the transcript covariance is proportional to the identity
  matrix `sigma^2 * I`, leaking zero directional information about `B`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def sample_covariance_2d(samples: list[tuple[float, float]]) -> tuple[float, float, float]:
    n = len(samples)
    c00 = sum(x * x for x, _ in samples) / n
    c11 = sum(y * y for _, y in samples) / n
    c01 = sum(x * y for x, y in samples) / n
    return c00, c11, c01


def main():
    rng = seeded_rng(420)
    # Secret skewed 2D lattice basis B = [[b1x, b1y], [b2x, b2y]]
    b1 = (3.0, 2.0)
    b2 = (1.0, 3.0)
    # True Gram matrix G = B^T B / 3
    # Off-diagonal entry: (b1x*b1y + b2x*b2y) / 3 = (6 + 3)/3 = 3.0
    n_sigs = 4000

    # Vulnerable: uniform in parallelepiped P(B)
    vuln_sigs = []
    for _ in range(n_sigs):
        u1 = rng.uniform(-1.0, 1.0)
        u2 = rng.uniform(-1.0, 1.0)
        vuln_sigs.append((u1 * b1[0] + u2 * b2[0], u1 * b1[1] + u2 * b2[1]))

    c00_v, c11_v, c01_v = sample_covariance_2d(vuln_sigs)
    # Expected c01 = 3.0; strong off-diagonal correlation leaks secret basis geometry
    assert abs(c01_v - 3.0) < 0.35, f"Expected off-diagonal ~3.0, got {c01_v:.3f}"

    # Fixed: isotropic spherical Gaussian sampling (independent of B)
    fixed_sigs = [(rng.gauss(0.0, 2.0), rng.gauss(0.0, 2.0)) for _ in range(n_sigs)]
    c00_f, c11_f, c01_f = sample_covariance_2d(fixed_sigs)
    assert abs(c01_f) < 0.35, f"Isotropic Gaussian should have ~0 off-diagonal, got {c01_f:.3f}"

    print(
        f"c420_falcon_ggh_parallelepiped_signature_leak: parallelepiped cov_xy={c01_v:.2f} (true=3.00) leaks B, "
        f"isotropic Gaussian fix cov_xy={c01_f:.2f} PASS"
    )
    return {"vuln_cov_xy": round(c01_v, 3), "fixed_cov_xy": round(c01_f, 3)}


if __name__ == "__main__":
    main()
