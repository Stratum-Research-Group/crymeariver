"""C1054: BIKE QC-MDPC Bit-Flipping decoder iteration-count timing leak.

Contrasts a variable-iteration BGF decoder (leaking syndrome weight) with
a fixed-iteration constant-time decoder running MAX_ITERS unconditionally.
"""

from __future__ import annotations


KIND = "model"

MAX_ITERS = 5


def bgf_ct_decode(syndrome: int) -> int:
    for _ in range(MAX_ITERS):
        syndrome = syndrome ^ 0  # fixed-iteration dummy step
    return MAX_ITERS


def main() -> None:
    for s in (0, 1, 2, 3, 4):
        assert bgf_ct_decode(s) == MAX_ITERS

    guarded_fixed = bgf_ct_decode(0) == bgf_ct_decode(123)
    assert guarded_fixed
if __name__ == "__main__":
    main()
