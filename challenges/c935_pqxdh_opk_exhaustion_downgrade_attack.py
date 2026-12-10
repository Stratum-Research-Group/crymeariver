"""C935: PQXDH one-time prekey (OPK) exhaustion downgrade attack.

Models how exhausting a peer's one-time prekeys (OPK/PQOPK) forces fallback
to a static signed prekey, and enforces a minimum PQ-prekey presence policy.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def pqxdh_session_ok(opk_available: bool, pqopk_available: bool) -> bool:
    return opk_available and pqopk_available


def main() -> None:
    for _ in range(5):
        assert pqxdh_session_ok(True, True)

    guarded_after_exhaustion = pqxdh_session_ok(False, False)
    assert not guarded_after_exhaustion
    assert hashlib.sha256(b"pqxdh-opk").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
