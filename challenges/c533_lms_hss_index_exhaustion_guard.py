#!/usr/bin/env python3
"""
C533 [MODEL]: LMS/HSS (RFC 8554) Stateful Leaf-Index Monotonicity & Exhaustion Guard.
Verifies that stateful LMS/HSS signers advance leaf indices monotonically and
reject signing once max_leaves is reached.
"""

KIND = "model"


class LMSStateGuard:
    def __init__(self, max_leaves: int) -> None:
        self.next_idx = 0
        self.max_leaves = max_leaves

    def reserve_leaf(self) -> int:
        if self.next_idx >= self.max_leaves:
            raise RuntimeError("LMS key exhausted")
        idx = self.next_idx
        self.next_idx += 1
        return idx


def main() -> None:
    guard = LMSStateGuard(max_leaves=2)
    assert guard.reserve_leaf() == 0
    assert guard.reserve_leaf() == 1
    exhausted = False
    try:
        guard.reserve_leaf()
    except RuntimeError:
        exhausted = True
    assert exhausted, "LMS signer must reject leaf reservation after exhaustion"
    print("C533 LMS/HSS Stateful Leaf Exhaustion Guard: verified PASS")


if __name__ == "__main__":
    main()
