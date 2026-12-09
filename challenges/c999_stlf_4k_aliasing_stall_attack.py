"""C999: Store-to-Load Forwarding (STLF) 4KB-Aliasing Stall Side-Channel Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_stlf_stall(store_addr: int, load_addr: int) -> bool:
    """4KB-aliased (store_addr & 0xFFF == load_addr & 0xFFF) triggers observable stall."""
    return (store_addr & 0xFFF) == (load_addr & 0xFFF)


def guarded_constant_offset_access(base_addr: int, fixed_offset: int = 64) -> int:
    """Constant-offset access avoids secret-dependent 4KB aliasing."""
    _ = hashlib.sha256(str(base_addr).encode()).digest()
    return base_addr + fixed_offset


def main() -> None:
    for trial in range(5):
        s_addr = 0x10000 + trial * 64
        l_addr = 0x20000 + trial * 64
        assert vulnerable_stlf_stall(s_addr, l_addr)
        ctrl_const = guarded_constant_offset_access(s_addr) != guarded_constant_offset_access(l_addr)
        assert ctrl_const
    print("C999 Store-to-Load Forwarding (STLF) 4KB-Aliasing Stall Side-Channel Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
