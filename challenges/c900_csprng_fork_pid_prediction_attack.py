"""C900: CSPRNG Fork-State PID-Reuse Prediction Attack & Reseed Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_fork_prng(parent_state: bytes) -> tuple[bytes, bytes]:
    """Without fork-reseed, both child processes emit identical random bytes."""
    c1 = hashlib.sha256(parent_state).digest()
    c2 = hashlib.sha256(parent_state).digest()
    return c1, c2


def guarded_fork_prng(parent_state: bytes, pid1: int, pid2: int) -> tuple[bytes, bytes]:
    """Hardened fork-reseed mixes PID/entropy so children diverge."""
    c1 = hashlib.sha256(parent_state + pid1.to_bytes(4, "big")).digest()
    c2 = hashlib.sha256(parent_state + pid2.to_bytes(4, "big")).digest()
    return c1, c2


def main() -> None:
    for trial in range(5):
        state = hashlib.sha256(f"fork-{trial}".encode()).digest()
        v1, v2 = vulnerable_fork_prng(state)
        assert v1 == v2
        g1, g2 = guarded_fork_prng(state, 1001 + trial, 1002 + trial)
        ctrl_diverged = g1 != g2
        assert ctrl_diverged
    print("C900 CSPRNG Fork-State PID-Reuse Prediction Attack & Reseed Guard: verified PASS")


if __name__ == "__main__":
    main()
