"""C936: Double Ratchet MAX_SKIP DoS attack.

Enforces Signal Double Ratchet's MAX_SKIP bound on skipped message keys
(N - Nr <= MAX_SKIP) to prevent an attacker from triggering millions of
HMAC-SHA256 ratchet steps with a forged header counter.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

MAX_SKIP = 1000


def ratchet_skip_allowed(msg_n: int, recv_n: int) -> bool:
    return 0 <= msg_n - recv_n <= MAX_SKIP


def main() -> None:
    for n in range(5):
        assert ratchet_skip_allowed(n, 0)

    guarded_dos = ratchet_skip_allowed(10_000_000, 0)
    assert not guarded_dos
    assert hashlib.sha256(b"ratchet-chain").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
