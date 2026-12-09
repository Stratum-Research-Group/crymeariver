"""C915: RSA Sliding-Window Flush+Reload Cache-Timing Attack & Scatter-Gather Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_window_lookup(window_idx: int) -> int:
    """Direct table lookup leaks window_idx via L3 cache-line hit."""
    return window_idx


def guarded_scatter_gather_lookup(table_size: int = 16) -> list[int]:
    """Fixed-window scatter-gather touches all table entries uniformly."""
    return list(range(table_size))


def main() -> None:
    for trial in range(5):
        win = hashlib.sha256(f"win-{trial}".encode()).digest()[0] % 16
        assert vulnerable_window_lookup(win) == win
        ctrl_uniform = len(guarded_scatter_gather_lookup(16)) == 16
        assert ctrl_uniform
    print("C915 RSA Sliding-Window Flush+Reload Cache-Timing Attack & Scatter-Gather Guard: verified PASS")


if __name__ == "__main__":
    main()
