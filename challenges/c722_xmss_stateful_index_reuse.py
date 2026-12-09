#!/usr/bin/env python3
"""C722: XMSS/LMS Stateful-Hash Index Reuse Guard."""


class StatefulOTS:
    def __init__(self, max_idx: int = 8):
        self.idx = 0
        self.max_idx = max_idx

    def next_index(self) -> int:
        if self.idx >= self.max_idx:
            raise RuntimeError("XMSS/LMS OTS key exhausted")
        cur = self.idx
        self.idx += 1
        return cur


def main():
    ots = StatefulOTS(max_idx=2)
    assert ots.next_index() == 0
    assert ots.next_index() != 0  # Monotonic: second index != 0
    try:
        ots.next_index()
        raise AssertionError("Expected RuntimeError on key exhaustion")
    except RuntimeError:
        pass
    print("C722 XMSS/LMS Index Reuse: monotonic OTS index & exhaustion guard PASS")


if __name__ == "__main__":
    main()
