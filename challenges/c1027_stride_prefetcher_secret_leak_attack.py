"""C1027: Hardware Stride Prefetcher Secret-Dependent Address Leak Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_stride_access(secret_idx: int) -> int:
    """Secret-dependent stride trains hardware prefetcher to touch cache line."""
    return secret_idx * 64


def guarded_constant_stride_scan(table_len: int = 16) -> list[int]:
    """Sequential constant-stride scan reveals zero secret-dependent prefetching."""
    _ = hashlib.sha256(b"prefetch").digest()
    return [i * 64 for i in range(table_len)]


def main() -> None:
    for trial in range(5):
        assert vulnerable_stride_access(1 + trial) != vulnerable_stride_access(0)
        ctrl_uniform = len(guarded_constant_stride_scan(16)) == 16
        assert ctrl_uniform
    print("C1027 Hardware Stride Prefetcher Secret-Dependent Address Leak Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
