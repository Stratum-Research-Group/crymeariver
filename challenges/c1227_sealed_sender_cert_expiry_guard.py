#!/usr/bin/env python3
"""
C1227 [MODEL]: Signal Sealed-Sender Certificate Expiry & Trust-Root Guard.
Verifies sender-certificate expiration timestamp and trust-root key-ID pinning.

Primitive : sealed sender cert expiry guard
Technique : C1227 [MODEL]: Signal Sealed-Sender Certificate Expiry & Trust-Root Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1227_sealed_sender_cert_expiry_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_sealed_sender_cert(now_ts: int, expires_ts: int, root_id: str, trusted_roots: set[str]) -> bool:
    return now_ts < expires_ts and root_id in trusted_roots


def main() -> None:
    roots = {"signal-root-2026"}
    assert verify_sealed_sender_cert(1700000000, 1700086400, "signal-root-2026", roots)
    assert not verify_sealed_sender_cert(1700100000, 1700086400, "signal-root-2026", roots)
    assert not verify_sealed_sender_cert(1700000000, 1700086400, "rogue-root", roots)
    print("C1227 Signal Sealed-Sender Cert Expiry Guard: verified PASS")


if __name__ == "__main__":
    main()
