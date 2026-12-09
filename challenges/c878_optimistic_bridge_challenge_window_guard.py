"""C878: Optimistic Bridge Challenge-Window & Finality Guard."""

from __future__ import annotations

KIND = "model"


def finalize_bridge_withdrawal(
    *,
    submitted_at: int,
    now_ts: int,
    challenge_window_sec: int,
    disputed: bool,
    proven_root: str,
    expected_root: str,
) -> tuple[bool, str]:
    if disputed:
        return False, "withdrawal_disputed"
    if now_ts < submitted_at + challenge_window_sec:
        return False, "challenge_window_open"
    if proven_root != expected_root:
        return False, "state_root_mismatch"
    return True, "ok"


def main() -> None:
    ok, reason = finalize_bridge_withdrawal(
        submitted_at=1000,
        now_ts=1000 + 604800,
        challenge_window_sec=604800,
        disputed=False,
        proven_root="0xabc",
        expected_root="0xabc",
    )
    assert ok and reason == "ok"

    ok2, reason2 = finalize_bridge_withdrawal(
        submitted_at=1000,
        now_ts=1000 + 3600,
        challenge_window_sec=604800,
        disputed=False,
        proven_root="0xabc",
        expected_root="0xabc",
    )
    assert not ok2 and reason2 == "challenge_window_open"

    ok3, reason3 = finalize_bridge_withdrawal(
        submitted_at=1000,
        now_ts=1000 + 604800,
        challenge_window_sec=604800,
        disputed=True,
        proven_root="0xabc",
        expected_root="0xabc",
    )
    assert not ok3 and reason3 == "withdrawal_disputed"
    print("C878 Optimistic Bridge Challenge-Window & Finality Guard: verified PASS")


if __name__ == "__main__":
    main()
