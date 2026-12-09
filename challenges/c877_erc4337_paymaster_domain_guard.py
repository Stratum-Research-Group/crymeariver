"""C877: ERC-4337 Paymaster Signature Domain & Time-Window Guard."""

from __future__ import annotations

import hashlib
import hmac

KIND = "model"


def verify_paymaster_data(
    *,
    chain_id: int,
    entry_point: str,
    sender: str,
    nonce: int,
    valid_after: int,
    valid_until: int,
    now_ts: int,
    secret_key: bytes,
    presented_mac: str,
) -> tuple[bool, str]:
    if valid_until <= valid_after or now_ts < valid_after or now_ts > valid_until:
        return False, "paymaster_window_invalid"
    msg = f"{chain_id}:{entry_point}:{sender}:{nonce}:{valid_after}:{valid_until}".encode("ascii")
    expected = hmac.new(secret_key, msg, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, presented_mac):
        return False, "paymaster_sig_mismatch"
    return True, "ok"


def main() -> None:
    key = b"paymaster-test-key"
    msg = b"1:0xEP:0xUser:7:100:200"
    mac = hmac.new(key, msg, hashlib.sha256).hexdigest()

    ok, reason = verify_paymaster_data(
        chain_id=1,
        entry_point="0xEP",
        sender="0xUser",
        nonce=7,
        valid_after=100,
        valid_until=200,
        now_ts=150,
        secret_key=key,
        presented_mac=mac,
    )
    assert ok and reason == "ok"

    ok2, reason2 = verify_paymaster_data(
        chain_id=10,
        entry_point="0xEP",
        sender="0xUser",
        nonce=7,
        valid_after=100,
        valid_until=200,
        now_ts=150,
        secret_key=key,
        presented_mac=mac,
    )
    assert not ok2 and reason2 == "paymaster_sig_mismatch"
    print("C877 ERC-4337 Paymaster Signature Domain & Time-Window Guard: verified PASS")


if __name__ == "__main__":
    main()
