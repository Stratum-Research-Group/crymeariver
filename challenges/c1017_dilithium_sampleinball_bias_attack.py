"""C1017: ML-DSA (Dilithium) SampleInBall c-Challenge Sparse-Weight Bias Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_sample_in_ball(c_coeffs: list[int]) -> bool:
    """Naive verifier accepts challenge c without checking exact Hamming weight tau."""
    return all(v in (-1, 0, 1) for v in c_coeffs)


def guarded_sample_in_ball(c_coeffs: list[int], expected_tau: int = 39) -> tuple[bool, str]:
    """FIPS 204 SampleInBall enforces exact Hamming weight tau and {-1,0,1} entries."""
    _ = hashlib.sha256(bytes(v + 1 for v in c_coeffs)).digest()
    if not all(v in (-1, 0, 1) for v in c_coeffs):
        return False, "invalid_challenge_coeff"
    weight = sum(1 for v in c_coeffs if v != 0)
    if weight != expected_tau:
        return False, "challenge_weight_bias_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        low_weight_c = [1] * (10 + trial) + [0] * (246 - trial)
        assert vulnerable_sample_in_ball(low_weight_c)
        ok, reason = guarded_sample_in_ball(low_weight_c, expected_tau=39)
        ctrl_blocked = (not ok) and reason == "challenge_weight_bias_rejected"
        assert ctrl_blocked
    print("C1017 ML-DSA (Dilithium) SampleInBall c-Challenge Sparse-Weight Bias Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
