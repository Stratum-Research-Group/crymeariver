"""C899: Argon2/scrypt Low-Memory-Cost Parameter Downgrade Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_kdf_verify(mem_kib: int, iterations: int, password: bytes) -> bytes:
    """Naive KDF accepts attacker-supplied mem_kib=8, allowing cheap brute force."""
    _ = (mem_kib, iterations)
    return hashlib.sha256(password).digest()


def guarded_kdf_verify(mem_kib: int, iterations: int, min_mem_kib: int, min_iters: int) -> tuple[bool, str]:
    """Hardened KDF policy rejects downgraded memory/iteration parameters."""
    if mem_kib < min_mem_kib or iterations < min_iters:
        return False, "kdf_cost_downgrade_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        pw = f"pw-{trial}".encode()
        assert len(vulnerable_kdf_verify(8, 1, pw)) == 32
        ok, reason = guarded_kdf_verify(mem_kib=8, iterations=1, min_mem_kib=65536, min_iters=3)
        ctrl_blocked = (not ok) and reason == "kdf_cost_downgrade_rejected"
        assert ctrl_blocked
    print("C899 Argon2/scrypt Low-Memory-Cost Parameter Downgrade Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
