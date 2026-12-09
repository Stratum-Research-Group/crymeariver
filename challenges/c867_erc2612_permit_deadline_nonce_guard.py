#!/usr/bin/env python3
"""
C867 [MODEL]: ERC-2612 `permit` Deadline Expiry & Sequential Nonce Guard.
Verifies `now_ts <= deadline` and exact `nonce == expected_nonce` increment.
"""

KIND = "model"


class ERC2612NonceGuard:
    def __init__(self) -> None:
        self.nonces: dict[str, int] = {}

    def use_permit(self, owner: str, nonce: int, deadline: int, now_ts: int) -> bool:
        if now_ts > deadline or nonce != self.nonces.get(owner, 0):
            return False
        self.nonces[owner] = nonce + 1
        return True


def main() -> None:
    g = ERC2612NonceGuard()
    assert g.use_permit("0xAlice", nonce=0, deadline=2000, now_ts=1500)
    assert not g.use_permit("0xAlice", nonce=0, deadline=2000, now_ts=1500)
    assert not g.use_permit("0xAlice", nonce=1, deadline=1000, now_ts=1500)
    print("C867 ERC-2612 Permit Deadline & Nonce Guard: verified PASS")


if __name__ == "__main__":
    main()
