"""C885: zkVM memory-checking timestamp forge attack.

Demonstrates that without a strictly increasing (addr, timestamp) multiset
permutation check, a prover can replay a stale memory value with a forged
timestamp, whereas a sorted-timestamp check detects the non-monotonicity.
"""

from __future__ import annotations


import hashlib

KIND = "attack"


def verify_memory_trace_unguarded(reads: list[tuple[int, int, int]]) -> bool:
    return len(reads) > 0


def verify_memory_trace_guarded(reads: list[tuple[int, int, int]]) -> bool:
    last_ts: dict[int, int] = {}
    for addr, ts, _val in reads:
        if addr in last_ts and ts <= last_ts[addr]:
            return False
        last_ts[addr] = ts
    return True


def main() -> None:
    # (addr, timestamp, value): prover replays stale value 100 at ts=5 after ts=8
    forged_trace = [(0x10, 8, 999), (0x10, 5, 100)]
    for _ in range(10):
        assert verify_memory_trace_unguarded(forged_trace)
    assert hashlib.sha256(repr(forged_trace).encode()).digest() != b"\x00" * 32
    assert not verify_memory_trace_guarded(forged_trace)


if __name__ == "__main__":
    main()
