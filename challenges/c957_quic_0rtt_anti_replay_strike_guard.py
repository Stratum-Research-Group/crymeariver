#!/usr/bin/env python3
"""
C672 [MODEL]: QUIC 0-RTT Anti-Replay Strike-Register & Idempotency Guard.
Verifies single-use 0-RTT session ticket strike-register enforcement.
"""

KIND = "model"


class QUIC0RTTStrikeRegister:
    def __init__(self) -> None:
        self.used_tickets: set[bytes] = set()

    def accept_early_data(self, ticket_id: bytes, is_idempotent: bool) -> bool:
        if not is_idempotent or ticket_id in self.used_tickets:
            return False
        self.used_tickets.add(ticket_id)
        return True


def main() -> None:
    reg = QUIC0RTTStrikeRegister()
    assert reg.accept_early_data(b"tkt-1", is_idempotent=True)
    assert not reg.accept_early_data(b"tkt-1", is_idempotent=True)
    assert not reg.accept_early_data(b"tkt-2", is_idempotent=False)
    print("C672 QUIC 0-RTT Strike-Register Guard: verified PASS")


if __name__ == "__main__":
    main()
