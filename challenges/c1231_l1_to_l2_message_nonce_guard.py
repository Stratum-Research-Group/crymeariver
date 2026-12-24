#!/usr/bin/env python3
"""
C1231 [MODEL]: Cross-Rollup L1-to-L2 Message-Nonce Monotonicity Guard.
Verifies strict sequential L1->L2 deposit/message nonce processing.

Primitive : l1 to l2 message nonce guard
Technique : C1231 [MODEL]: Cross-Rollup L1-to-L2 Message-Nonce Monotonicity Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1231_l1_to_l2_message_nonce_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class L1L2BridgeQueue:
    def __init__(self) -> None:
        self.expected_nonce = 0

    def process(self, msg_nonce: int) -> bool:
        if msg_nonce != self.expected_nonce:
            return False
        self.expected_nonce += 1
        return True


def main() -> None:
    q = L1L2BridgeQueue()
    assert q.process(0)
    assert not q.process(0)
    assert not q.process(2)
    print("C1231 L1-to-L2 Message-Nonce Monotonicity Guard: verified PASS")


if __name__ == "__main__":
    main()
