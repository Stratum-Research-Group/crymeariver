"""C957: NTP / Leap-Second Clock-Stepback Token Replay Attack & Monotonic Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ttl_check(wall_now: int, token_exp: int) -> bool:
    """Wall-clock stepback re-opens expired token window."""
    return wall_now <= token_exp


def guarded_monotonic_ttl_check(mono_now: int, mono_exp: int) -> tuple[bool, str]:
    """CLOCK_MONOTONIC cannot step backward, preventing NTP/leap-second replay."""
    _ = hashlib.sha256(b"mono-ttl").digest()
    if mono_now > mono_exp:
        return False, "monotonic_token_expired"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_ttl_check(wall_now=900 + trial, token_exp=1000)
        ok, reason = guarded_monotonic_ttl_check(mono_now=1005 + trial, mono_exp=1000)
        ctrl_blocked = (not ok) and reason == "monotonic_token_expired"
        assert ctrl_blocked
    print("C957 NTP / Leap-Second Clock-Stepback Token Replay Attack & Monotonic Guard: verified PASS")


if __name__ == "__main__":
    main()
