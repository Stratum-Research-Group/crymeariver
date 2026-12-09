"""C1010: EVM CREATE2 + SELFDESTRUCT Metamorphic Contract Swap Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_contract_trust(addr: str, audited_addrs: set[str]) -> bool:
    """Trusting address alone misses CREATE2 redeployment of different bytecode."""
    return addr in audited_addrs


def guarded_extcodehash_pinning(
    addr: str, current_codehash: str, pinned_codehash: str
) -> tuple[bool, str]:
    """Hardened caller pins EXTCODEHASH alongside contract address."""
    _ = hashlib.sha256(addr.encode()).digest()
    if current_codehash != pinned_codehash:
        return False, "metamorphic_codehash_changed"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        addr = f"0xMeta{trial}"
        h_audited = hashlib.sha256(b"good-bytecode").hexdigest()
        h_evil = hashlib.sha256(f"evil-bytecode-{trial}".encode()).hexdigest()
        assert vulnerable_contract_trust(addr, {addr})
        ok, reason = guarded_extcodehash_pinning(addr, h_evil, h_audited)
        ctrl_blocked = (not ok) and reason == "metamorphic_codehash_changed"
        assert ctrl_blocked
    print("C1010 EVM CREATE2 + SELFDESTRUCT Metamorphic Contract Swap Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
