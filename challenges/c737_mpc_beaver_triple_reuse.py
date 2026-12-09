#!/usr/bin/env python3
"""C737 [MODEL]: MPC Beaver Triple Reuse Detection."""

KIND = "model"


class BeaverPool:
    def __init__(self, count: int):
        self.used: set[int] = set()
        self.count = count

    def consume(self, triple_id: int) -> bool:
        if triple_id < 0 or triple_id >= self.count or triple_id in self.used:
            return False
        self.used.add(triple_id)
        return True


def main():
    pool = BeaverPool(4)
    assert pool.consume(0)
    assert not pool.consume(0)
    print("C737 MPC Beaver Triple: single-use consumption enforced PASS")


if __name__ == "__main__":
    main()
