"""C999: TLS 1.3 0-RTT session ticket AEAD decryption and single-use replay guard.

Encrypts a TLS-style session ticket with AES-256-GCM bound to ticket AAD,
derives a 0-RTT early-data key via HKDF-SHA256, and rejects replayed tickets.

Primitive : tls 0rtt session ticket replay guard
Technique : C999: TLS 1.3 0-RTT session ticket AEAD decryption and single-use replay guard.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c999_tls_0rtt_session_ticket_replay_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

KIND = "model"
SCALE = "library"


class TicketServer:
    def __init__(self, ste_key: bytes) -> None:
        self._aead = AESGCM(ste_key)
        self._seen_tickets: set[bytes] = set()

    def issue_ticket(self, psk: bytes, ticket_id: bytes) -> bytes:
        nonce = hashlib.sha256(b"nonce:" + ticket_id).digest()[:12]
        ct = self._aead.encrypt(nonce, psk + ticket_id, b"tls13-ticket-v1")
        return nonce + ct

    def accept_0rtt(self, ticket_blob: bytes, is_idempotent: bool) -> bytes | None:
        if not is_idempotent or len(ticket_blob) < 13:
            return None
        nonce, ct = ticket_blob[:12], ticket_blob[12:]
        try:
            pt = self._aead.decrypt(nonce, ct, b"tls13-ticket-v1")
        except InvalidTag:
            return None
        psk, ticket_id = pt[:32], pt[32:]
        if ticket_id in self._seen_tickets:
            return None
        self._seen_tickets.add(ticket_id)
        return HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=ticket_id,
            info=b"tls13 c e traffic",
        ).derive(psk)


def main() -> None:
    ste_key = hashlib.sha256(b"session-ticket-encryption-key").digest()
    srv = TicketServer(ste_key)
    rng = seeded_rng(873)
    psk = rng.randbytes(32)
    ticket = srv.issue_ticket(psk, b"tid-0001")

    early_key = srv.accept_0rtt(ticket, is_idempotent=True)
    assert early_key is not None and len(early_key) == 32
    # Negative controls: replay of same ticket and non-idempotent request
    assert srv.accept_0rtt(ticket, is_idempotent=True) is None
    ticket2 = srv.issue_ticket(psk, b"tid-0002")
    assert srv.accept_0rtt(ticket2, is_idempotent=False) is None


if __name__ == "__main__":
    main()
