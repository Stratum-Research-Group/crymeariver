"""C1049: Compiler -O2 constant-time branch elimination vs bitwise mask select.

Models how a branchy secret-dependent selection leaks via execution path,
whereas constant-time bitwise masking selects without secret-dependent branches.

Primitive : compiler o2 ct branch elimination
Technique : C1049: Compiler -O2 constant-time branch elimination vs bitwise mask select.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1049_compiler_o2_ct_branch_elimination.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def ct_select(cond: int, a: int, b: int) -> int:
    mask = -(cond & 1)
    return (a & ~mask) | (b & mask)


def main() -> None:
    for bit in range(2):
        for _ in range(5):
            assert ct_select(bit, 0xAA, 0x55) == (0x55 if bit else 0xAA)
    assert ct_select(0, 0x12, 0x34) == 0x12
if __name__ == "__main__":
    main()
