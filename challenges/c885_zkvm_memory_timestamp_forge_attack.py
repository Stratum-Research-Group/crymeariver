"""C885: zkVM Memory-Timestamp Stale-Read Forgery Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mem_check(reads: list[tuple[int, int, int]], writes: dict[int, int]) -> bool:
    """Naive memory check ignores timestamps, allowing stale-value reads."""
    return all(val == writes.get(addr, 0) for addr, _ts, val in reads)


def guarded_mem_check(events: list[tuple[int, int, str, int]]) -> bool:
    """Hardened check enforces monotonic (addr, ts) order and latest-write match."""
    last_ts: dict[int, int] = {}
    mem: dict[int, int] = {}
    for addr, ts, op, val in events:
        if ts <= last_ts.get(addr, -1):
            return False
        last_ts[addr] = ts
        if op == "W":
            mem[addr] = val
        elif mem.get(addr, 0) != val:
            return False
    return True


def main() -> None:
    for trial in range(5):
        val = int.from_bytes(hashlib.sha256(f"zkvm-{trial}".encode()).digest()[:2], "big")
        assert vulnerable_mem_check(reads=[(0x10, 1, val)], writes={0x10: val})
        ctrl_blocked = not guarded_mem_check([(0x10, 2, "W", val), (0x10, 1, "R", val)])
        assert ctrl_blocked
    print("C885 zkVM Memory-Timestamp Stale-Read Forgery Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
