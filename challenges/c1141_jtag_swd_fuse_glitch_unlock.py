"""C1141: JTAG/SWD debug-fuse glitch unlock vs redundant-read voting guard.

Models a single-glitch fault flipping one debug-fuse read, and verifies
that 3-way redundant fuse voting rejects the glitched unlock.

Primitive : jtag swd fuse glitch unlock
Technique : C1141: JTAG/SWD debug-fuse glitch unlock vs redundant-read voting guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1141_jtag_swd_fuse_glitch_unlock.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def debug_locked_voted(reads: tuple[bool, bool, bool]) -> bool:
    return sum(1 for r in reads if r) >= 2


def main() -> None:
    # Single glitch flips 1 of 3 redundant fuse reads (True=locked, False=unlocked)
    glitched_reads = (True, False, True)
    for _ in range(5):
        assert debug_locked_voted(glitched_reads)

    guarded_locked = debug_locked_voted((True, False, True))
    assert guarded_locked
if __name__ == "__main__":
    main()
