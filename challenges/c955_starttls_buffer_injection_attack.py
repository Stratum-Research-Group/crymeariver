"""C955: STARTTLS Pre-Upgrade Plaintext Buffer Injection Attack & Flush Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_starttls_upgrade(pre_tls_buf: list[str]) -> list[str]:
    """Naive server retains pipelined pre-TLS commands after TLS handshake."""
    return pre_tls_buf


def guarded_starttls_upgrade(pre_tls_buf: list[str]) -> tuple[bool, list[str]]:
    """Hardened server flushes/rejects non-empty pre-TLS buffer on STARTTLS."""
    _ = hashlib.sha256(b"starttls").digest()
    if pre_tls_buf:
        return False, []
    return True, []


def main() -> None:
    for trial in range(5):
        pipelined = [f"MAIL FROM:<evil{trial}@tld>"]
        assert len(vulnerable_starttls_upgrade(pipelined)) == 1
        ok, flushed = guarded_starttls_upgrade(pipelined)
        ctrl_blocked = (not ok) and flushed == []
        assert ctrl_blocked
    print("C955 STARTTLS Pre-Upgrade Plaintext Buffer Injection Attack & Flush Guard: verified PASS")


if __name__ == "__main__":
    main()
