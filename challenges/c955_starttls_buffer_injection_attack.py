"""C955: STARTTLS plaintext buffer injection attack.

Models how pipelined commands after STARTTLS ('STARTTLS\\r\\nINJECTED')
can be executed in the post-TLS session if the pre-TLS buffer is not
rejected/flushed before the TLS handshake.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def starttls_upgrade_allowed(trailing_pre_tls_bytes: bytes) -> bool:
    return len(trailing_pre_tls_bytes) == 0


def main() -> None:
    pipelined = b"MAIL FROM:<attacker@evil.test>\r\n"
    for _ in range(5):
        assert len(pipelined) > 0

    guarded_ok = starttls_upgrade_allowed(pipelined)
    assert not guarded_ok
    assert hashlib.sha256(pipelined).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
