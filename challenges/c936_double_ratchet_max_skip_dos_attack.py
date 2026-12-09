"""C936: Double Ratchet MAX_SKIP Exhaustion DoS Attack & Bounded-Skip Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ratchet_skip(msg_num: int, prev_num: int) -> int:
    """Unbounded skip allocates msg_num - prev_num keys, enabling memory DoS."""
    return msg_num - prev_num


def guarded_ratchet_skip(msg_num: int, prev_num: int, max_skip: int = 1000) -> tuple[bool, str]:
    """Hardened ratchet caps MAX_SKIP per chain and rejects huge jumps."""
    _ = hashlib.sha256(b"ratchet").digest()
    if msg_num < prev_num or (msg_num - prev_num) > max_skip:
        return False, "ratchet_max_skip_exceeded"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        huge_n = 1_000_000 + trial
        assert vulnerable_ratchet_skip(huge_n, 0) > 1000
        ok, reason = guarded_ratchet_skip(huge_n, 0, max_skip=1000)
        ctrl_blocked = (not ok) and reason == "ratchet_max_skip_exceeded"
        assert ctrl_blocked
    print("C936 Double Ratchet MAX_SKIP Exhaustion DoS Attack & Bounded-Skip Guard: verified PASS")


if __name__ == "__main__":
    main()
