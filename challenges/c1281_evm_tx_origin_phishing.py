"""C1281: EVM tx.origin phishing attack vs msg.sender authorization guard.

Demonstrates how tx.origin == owner allows a phishing contract to drain
funds when invoked by owner, whereas msg.sender == owner blocks it.

Primitive : evm tx origin phishing
Technique : C1281: EVM tx.origin phishing attack vs msg.sender authorization guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1281_evm_tx_origin_phishing.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def authorize_transfer(tx_origin: bytes, msg_sender: bytes, owner: bytes, use_msg_sender: bool) -> bool:
    caller = msg_sender if use_msg_sender else tx_origin
    return caller == owner


def main() -> None:
    owner = b"\x11" * 20
    phishing_contract = b"\xee" * 20
    for _ in range(5):
        assert authorize_transfer(owner, phishing_contract, owner, use_msg_sender=False)

    guarded_blocked = not authorize_transfer(owner, phishing_contract, owner, use_msg_sender=True)
    assert guarded_blocked
    assert hashlib.sha256(owner).digest() != hashlib.sha256(phishing_contract).digest()


if __name__ == "__main__":
    main()
