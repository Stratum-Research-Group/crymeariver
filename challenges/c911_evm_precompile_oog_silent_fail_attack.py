"""C911: EVM Precompile Gas-Exhaustion Silent-Failure Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_precompile_call(success: bool, returndata: bytes) -> bool:
    """Naive caller ignores success=False when returndata is empty."""
    _ = hashlib.sha256(returndata).digest()
    return len(returndata) == 0 or success


def guarded_precompile_call(success: bool, returndata: bytes, expected_len: int) -> tuple[bool, str]:
    """Hardened caller requires success=True and exact returndatasize."""
    if not success or len(returndata) != expected_len:
        return False, "precompile_call_failed"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_precompile_call(success=False, returndata=b"")
        ok, reason = guarded_precompile_call(success=False, returndata=b"", expected_len=32 + trial)
        ctrl_blocked = (not ok) and reason == "precompile_call_failed"
        assert ctrl_blocked
    print("C911 EVM Precompile Gas-Exhaustion Silent-Failure Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
