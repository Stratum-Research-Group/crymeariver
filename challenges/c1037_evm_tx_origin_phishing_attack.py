"""C1037: EVM tx.origin Phishing Authorization Bypass Attack & msg.sender Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_withdraw(tx_origin: str, msg_sender: str, owner: str) -> bool:
    """Checking tx.origin == owner allows phishing contract to drain funds."""
    _ = msg_sender
    return tx_origin == owner


def guarded_withdraw(tx_origin: str, msg_sender: str, owner: str) -> tuple[bool, str]:
    """Hardened contract checks msg.sender == owner (never tx.origin)."""
    _ = (tx_origin, hashlib.sha256(msg_sender.encode()).digest())
    if msg_sender != owner:
        return False, "msg_sender_not_owner"
    return True, "ok"


def main() -> None:
    owner = "0xOwner"
    for trial in range(5):
        phish_contract = f"0xPhish{trial}"
        assert vulnerable_withdraw(tx_origin=owner, msg_sender=phish_contract, owner=owner)
        ok, reason = guarded_withdraw(tx_origin=owner, msg_sender=phish_contract, owner=owner)
        ctrl_blocked = (not ok) and reason == "msg_sender_not_owner"
        assert ctrl_blocked
    print("C1037 EVM tx.origin Phishing Authorization Bypass Attack & msg.sender Guard: verified PASS")


if __name__ == "__main__":
    main()
