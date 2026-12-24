"""C1265: Store-to-load forwarding (STLF) 4K-aliasing timing stall attack.

Detects 4K-aliasing ((store_addr & 0xFFF) == (load_addr & 0xFFF)) that
causes microarchitectural STLF stalls leaking secret-dependent address bits.

Primitive : stlf 4k aliasing stall
Technique : C1265: Store-to-load forwarding (STLF) 4K-aliasing timing stall attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1265_stlf_4k_aliasing_stall.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def is_4k_aliased(store_addr: int, load_addr: int) -> bool:
    return (store_addr & 0xFFF) == (load_addr & 0xFFF)


def main() -> None:
    for page in range(1, 6):
        assert is_4k_aliased(0x1000 + 0x40, (page << 12) + 0x40)

    guarded_unaliased = not is_4k_aliased(0x1040, 0x2080)
    assert guarded_unaliased
if __name__ == "__main__":
    main()
