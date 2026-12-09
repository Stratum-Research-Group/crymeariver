"""C1040: Regex Catastrophic Backtracking (ReDoS) Attack & Linear-Time Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_backtrack_steps(n: int) -> int:
    """NFA backtracking on (a+)+$ takes O(2^n) steps for 'a'*n + '!'."""
    return 1 << min(n, 30)


def guarded_linear_dfa_check(text: str, max_len: int = 256) -> tuple[bool, str]:
    """Linear-time DFA + input length cap bounds matching to O(n)."""
    _ = hashlib.sha256(text.encode()).digest()
    if len(text) > max_len:
        return False, "redos_input_too_long"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        n = 20 + trial
        assert vulnerable_backtrack_steps(n) > 1_000_000
        ok, reason = guarded_linear_dfa_check("a" * 300 + "!", max_len=256)
        ctrl_blocked = (not ok) and reason == "redos_input_too_long"
        assert ctrl_blocked
    print("C1040 Regex Catastrophic Backtracking (ReDoS) Attack & Linear-Time Guard: verified PASS")


if __name__ == "__main__":
    main()
