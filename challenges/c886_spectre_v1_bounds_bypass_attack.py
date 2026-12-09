"""C886: Spectre v1 Bounds-Check Bypass Leak Attack & Index-Masking Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_speculative_read(buf: bytes, idx: int, array_len: int) -> int:
    """Simulates mispredicted speculative read bypassing idx < array_len."""
    _ = idx < array_len
    return buf[idx]


def guarded_nospec_read(buf: bytes, idx: int, array_len: int) -> int:
    """Hardened array_index_nospec: branchless mask forces OOB idx to 0."""
    mask = -1 if 0 <= idx < array_len else 0
    return buf[idx & mask]


def main() -> None:
    for trial in range(5):
        secret = hashlib.sha256(f"spectre-{trial}".encode()).digest()[:8]
        buf = b"PUBLIC!!" + secret
        leaked = vulnerable_speculative_read(buf, idx=8, array_len=8)
        assert leaked == secret[0]
        ctrl_safe = guarded_nospec_read(buf, idx=8, array_len=8)
        assert ctrl_safe == ord("P")
    print("C886 Spectre v1 Bounds-Check Bypass Leak Attack & Index-Masking Guard: verified PASS")


if __name__ == "__main__":
    main()
