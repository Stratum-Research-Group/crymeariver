"""C920: Spectre-RSB Return-Stack Underflow Attack & Retpoline/RSB-Stuffing Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_rsb_ret(rsb_depth: int, btb_target: str) -> str:
    """When RSB underflows (depth <= 0), CPU falls back to attacker-trained BTB."""
    return btb_target if rsb_depth <= 0 else "legit_caller"


def guarded_rsb_stuffing_ret(rsb_stuffed: bool) -> tuple[bool, str]:
    """RSB stuffing + IBRS/retpoline prevents BTB fallback on context switch."""
    if not rsb_stuffed:
        return False, "rsb_underflow_btb_fallback"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = hashlib.sha256(f"rsb-{trial}".encode()).digest()
        assert vulnerable_rsb_ret(rsb_depth=0, btb_target="gadget") == "gadget"
        ok, reason = guarded_rsb_stuffing_ret(rsb_stuffed=False)
        ctrl_blocked = (not ok) and reason == "rsb_underflow_btb_fallback"
        assert ctrl_blocked
    print("C920 Spectre-RSB Return-Stack Underflow Attack & Retpoline/RSB-Stuffing Guard: verified PASS")


if __name__ == "__main__":
    main()
