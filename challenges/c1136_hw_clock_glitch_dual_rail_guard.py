#!/usr/bin/env python3
"""
C1136 [MODEL]: Hardware Clock-Glitch Dual-Rail Counter Redundancy Guard.
Verifies inverted dual-rail loop counter consistency (cnt + inv_cnt == 0xFF).

Primitive : hw clock glitch dual rail guard
Technique : C1136 [MODEL]: Hardware Clock-Glitch Dual-Rail Counter Redundancy Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1136_hw_clock_glitch_dual_rail_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_dual_rail_counter(cnt: int, inv_cnt: int) -> bool:
    return (cnt ^ inv_cnt) == 0xFF and 0 <= cnt <= 0xFF


def main() -> None:
    assert verify_dual_rail_counter(10, 10 ^ 0xFF)
    assert not verify_dual_rail_counter(9, 10 ^ 0xFF)
    print("C1136 Hardware Clock-Glitch Dual-Rail Counter Guard: verified PASS")


if __name__ == "__main__":
    main()
