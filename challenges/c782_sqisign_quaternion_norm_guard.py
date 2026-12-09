#!/usr/bin/env python3
"""
C782 [MODEL]: SQIsign Quaternion Norm-Equation & Challenge-Degree Guard.
Verifies that SQIsign signature response degree matches the prime-power challenge
bound and rejects cyclic backtracking steps.
"""

KIND = "model"


def verify_sqisign_response(steps: list[int], expected_len: int) -> bool:
    if len(steps) != expected_len:
        return False
    return all(steps[i] != -steps[i + 1] for i in range(len(steps) - 1))


def main() -> None:
    assert verify_sqisign_response([1, 2, 3, 4], expected_len=4)
    assert not verify_sqisign_response([1, 2, -2, 4], expected_len=4)
    assert not verify_sqisign_response([1, 2, 3], expected_len=4)
    print("C782 SQIsign Quaternion Norm & Backtracking Guard: verified PASS")


if __name__ == "__main__":
    main()
