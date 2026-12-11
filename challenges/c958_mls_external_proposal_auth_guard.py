#!/usr/bin/env python3
"""
C673 [MODEL]: MLS (RFC 9420) External-Proposal Sender-Auth & Policy Guard.
Verifies that external Add/Remove proposals originate from an allowlisted
external_senders credential.
"""

KIND = "model"


def accept_external_proposal(sender_id: str, allowed_senders: set[str], proposal_type: str) -> bool:
    return sender_id in allowed_senders and proposal_type in {"add", "remove"}


def main() -> None:
    allowed = {"ds-admin@corp.example"}
    assert accept_external_proposal("ds-admin@corp.example", allowed, "add")
    assert not accept_external_proposal("rogue@evil.example", allowed, "add")
    assert not accept_external_proposal("ds-admin@corp.example", allowed, "psk")
    print("C673 MLS External-Proposal Sender-Auth Guard: verified PASS")


if __name__ == "__main__":
    main()
