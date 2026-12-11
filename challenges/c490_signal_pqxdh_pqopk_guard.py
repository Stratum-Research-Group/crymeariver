#!/usr/bin/env python3
"""
C340 [MODEL]: Signal PQXDH One-Time Post-Quantum Prekey (`PQOPK`) Consumption Guard.
Verifies that each uploaded PQOPK is consumed at most once to preserve forward secrecy.
"""

KIND = "model"


class PQXDHPrekeyStore:
    def __init__(self, pqopk_ids: set[int]) -> None:
        self.available = set(pqopk_ids)

    def consume_pqopk(self, key_id: int) -> bool:
        if key_id not in self.available:
            return False
        self.available.remove(key_id)
        return True


def main() -> None:
    store = PQXDHPrekeyStore({101, 102})
    assert store.consume_pqopk(101)
    assert not store.consume_pqopk(101)
    print("C340 Signal PQXDH One-Time PQOPK Guard: verified PASS")


if __name__ == "__main__":
    main()
