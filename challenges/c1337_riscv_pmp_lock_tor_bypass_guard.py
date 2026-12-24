"""C1337: RISC-V PMP lock-bit and TOR/NAPOT range-matching enforcement.

Models priority-ordered RISC-V Physical Memory Protection (PMP) entries with
TOR (Top-of-Range) and NAPOT (Naturally Aligned Power-of-Two) decoding,
enforcing that locked (L=1) entries cannot be overwritten before reset.

Primitive : riscv pmp lock tor bypass guard
Technique : C1337: RISC-V PMP lock-bit and TOR/NAPOT range-matching enforcement.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1337_riscv_pmp_lock_tor_bypass_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

from dataclasses import dataclass

KIND = "model"


@dataclass
class PmpEntry:
    addr: int
    mode: str  # "OFF", "TOR", "NAPOT"
    r: bool
    w: bool
    x: bool
    locked: bool


def pmp_match(entries: list[PmpEntry], paddr: int) -> PmpEntry | None:
    prev_addr = 0
    for entry in entries:
        if entry.mode == "TOR":
            lo, hi = prev_addr, entry.addr
            if lo <= paddr < hi:
                return entry
        elif entry.mode == "NAPOT":
            # NAPOT encodes base + trailing ones for size = 2^(k+3)
            tz = (~entry.addr) & (entry.addr + 1)
            size = (tz.bit_length()) and (1 << (tz.bit_length() + 2))
            base = (entry.addr << 2) & ~(size - 1)
            if base <= paddr < base + size:
                return entry
        prev_addr = entry.addr << 2
    return None


def update_pmp(entries: list[PmpEntry], idx: int, new_entry: PmpEntry) -> bool:
    if entries[idx].locked:
        return False
    # If next entry is locked TOR, modifying entries[idx].addr would alter its lower bound
    if idx + 1 < len(entries) and entries[idx + 1].locked and entries[idx + 1].mode == "TOR":
        return False
    entries[idx] = new_entry
    return True


def main() -> None:
    entries = [
        PmpEntry(addr=0x1000 >> 2, mode="OFF", r=False, w=False, x=False, locked=False),
        PmpEntry(addr=0x2000, mode="TOR", r=True, w=False, x=True, locked=True),
    ]
    matched = pmp_match(entries, 0x1500)
    assert matched is not None and matched.r and not matched.w

    # Negative controls: cannot overwrite locked entry or its preceding TOR lower-bound entry
    assert not update_pmp(entries, 1, PmpEntry(0x3000, "TOR", True, True, True, False))
    assert not update_pmp(entries, 0, PmpEntry(0x0000, "OFF", False, False, False, False))


if __name__ == "__main__":
    main()
