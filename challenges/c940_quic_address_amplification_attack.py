"""C940: QUIC unvalidated-address amplification attack and 3x-cap guard.

Enforces QUIC's 3x amplification limit for unvalidated peer addresses until
an HMAC-SHA256 address-validation token is verified.
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def quic_send_allowed(bytes_recv: int, bytes_sent: int, addr_validated: bool) -> bool:
    if addr_validated:
        return True
    return bytes_sent <= 3 * bytes_recv


def main() -> None:
    key = hashlib.sha256(b"quic-retry-key").digest()
    tok = hmac.new(key, b"203.0.113.5:443", hashlib.sha256).digest()
    for _ in range(5):
        assert hmac.compare_digest(hmac.new(key, b"203.0.113.5:443", hashlib.sha256).digest(), tok)

    guarded_amp = quic_send_allowed(bytes_recv=1200, bytes_sent=10000, addr_validated=False)
    assert not guarded_amp


if __name__ == "__main__":
    main()
