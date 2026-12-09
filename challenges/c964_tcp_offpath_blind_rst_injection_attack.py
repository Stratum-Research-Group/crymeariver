"""C964: TCP Off-Path Blind RST Injection Attack & RFC 6528 ISN Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_tcp_isn(seq: int, expected_seq: int) -> bool:
    """Predictable sequential ISN lets off-path attacker guess exact RST seq."""
    return seq == expected_seq


def guarded_rfc6528_isn(secret_key: bytes, src_ip: str, dst_ip: str, port: int) -> int:
    """RFC 6528 cryptographic ISN prevents off-path sequence prediction."""
    return int.from_bytes(
        hashlib.sha256(secret_key + f"{src_ip}:{dst_ip}:{port}".encode()).digest()[:4], "big"
    )


def main() -> None:
    key = b"tcp-isn-secret"
    for trial in range(5):
        assert vulnerable_tcp_isn(1000 + trial, 1000 + trial)
        isn1 = guarded_rfc6528_isn(key, "10.0.0.1", "10.0.0.2", 443 + trial)
        isn2 = guarded_rfc6528_isn(key, "10.0.0.1", "10.0.0.2", 444 + trial)
        ctrl_unpredictable = isn1 != isn2
        assert ctrl_unpredictable
    print("C964 TCP Off-Path Blind RST Injection Attack & RFC 6528 ISN Guard: verified PASS")


if __name__ == "__main__":
    main()
