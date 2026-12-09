"""C901: Smart-Contract delegatecall Storage-Slot Collision Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_delegatecall(proxy_slots: dict[int, str], impl_slot: int, attacker: str) -> str:
    """Unstructured proxy storage lets impl_slot=0 overwrite proxy admin."""
    proxy_slots[impl_slot] = attacker
    return proxy_slots[0]


def guarded_eip1967_delegatecall(impl_slot: int, admin_slot: int) -> tuple[bool, str]:
    """EIP-1967 pseudorandom slots prevent impl/admin storage collision."""
    if impl_slot == admin_slot:
        return False, "storage_slot_collision"
    return True, "ok"


def main() -> None:
    eip1967_admin = int.from_bytes(hashlib.sha256(b"eip1967.proxy.admin").digest()[:8], "big")
    for trial in range(5):
        slots = {0: "0xAdmin"}
        assert vulnerable_delegatecall(slots, impl_slot=0, attacker=f"0xAttacker{trial}") == f"0xAttacker{trial}"
        ok, _ = guarded_eip1967_delegatecall(impl_slot=trial, admin_slot=eip1967_admin)
        ctrl_isolated = ok
        assert ctrl_isolated
    print("C901 Smart-Contract delegatecall Storage-Slot Collision Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
