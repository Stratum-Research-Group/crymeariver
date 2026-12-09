"""C1026: PortSmash SMT Execution-Port Contention Side-Channel Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_smt_port_latency(secret_bit: int) -> int:
    """Secret-dependent port-0 vs port-1 execution is observable by SMT sibling."""
    return 12 if secret_bit == 1 else 4


def guarded_nosmt_core_pinning(smt_enabled: bool, branchless: bool) -> tuple[bool, str]:
    """Disabling SMT (nosmt) + branchless constant-port execution blocks PortSmash."""
    _ = hashlib.sha256(b"portsmash").digest()
    if smt_enabled or not branchless:
        return False, "smt_port_contention_exposed"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_smt_port_latency(1) > vulnerable_smt_port_latency(0)
        ok, reason = guarded_nosmt_core_pinning(smt_enabled=True, branchless=False)
        ctrl_blocked = (not ok) and reason == "smt_port_contention_exposed"
        assert ctrl_blocked and guarded_nosmt_core_pinning(smt_enabled=False, branchless=True)[0]
    print("C1026 PortSmash SMT Execution-Port Contention Side-Channel Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
