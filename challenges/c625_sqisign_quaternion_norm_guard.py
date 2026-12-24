#!/usr/bin/env python3
"""
C625: SQIsign Quaternion Norm-Equation & Backtracking Guard
===========================================================
SQIsign responses represent non-backtracking walks of exact degree l^e
on a supersingular isogeny graph. Omitting the backtracking or norm
check lets an attacker pad a shorter walk with (s, -s) detours.

Primitive : sqisign quaternion norm guard
Technique : C625: SQIsign Quaternion Norm-Equation & Backtracking Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c625_sqisign_quaternion_norm_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "attack"

import secrets


def walk_norm(steps: list[int], base: int = 2) -> int:
    """Compute effective degree after canceling adjacent inverse steps."""
    reduced: list[int] = []
    for s in steps:
        if reduced and reduced[-1] == -s:
            reduced.pop()
        else:
            reduced.append(s)
    return base ** len(reduced)


def vulnerable_verify_response(steps: list[int], expected_len: int) -> bool:
    """Vulnerable: only checks raw step count, ignoring backtracking."""
    return len(steps) == expected_len


def strict_verify_response(steps: list[int], expected_len: int, base: int = 2) -> bool:
    """Mitigated: rejects backtracking and enforces exact norm base^expected_len."""
    if len(steps) != expected_len:
        return False
    if any(steps[i] == -steps[i + 1] for i in range(len(steps) - 1)):
        return False
    return walk_norm(steps, base) == base**expected_len


def main() -> None:
    rng = secrets.SystemRandom()
    recovered = 0
    ctrl = 0
    expected_len = 8
    for _ in range(5):
        # Craft a shorter 6-step walk padded with a (s, -s) backtracking detour
        prefix = [rng.choice([1, 2, 3]) for _ in range(4)]
        detour = rng.choice([1, 2, 3])
        forged_steps = prefix + [detour, -detour] + [rng.choice([1, 2, 3]) for _ in range(2)]

        if vulnerable_verify_response(forged_steps, expected_len):
            recovered += 1
        if strict_verify_response(forged_steps, expected_len):
            ctrl += 1

    assert recovered == 5, f"expected 5/5, got {recovered}"
    assert ctrl == 0, f"negative control failed: {ctrl}/5"
    print(f"C625 SQIsign Quaternion Norm & Backtracking Guard: recovered={recovered}/5, ctrl={ctrl}/5 PASS")


if __name__ == "__main__":
    main()
