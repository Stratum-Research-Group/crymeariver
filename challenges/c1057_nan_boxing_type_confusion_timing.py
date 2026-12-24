"""C1057: NaN-boxing type-confusion attack vs strict 16-bit tag check.

Models IEEE-754 quiet-NaN pointer boxing (0x7FF8_0000_0000_0000 | ptr)
and enforces exact 16-bit NaN-tag validation before unboxing a pointer.

Primitive : nan boxing type confusion timing
Technique : C1057: NaN-boxing type-confusion attack vs strict 16-bit tag check.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1057_nan_boxing_type_confusion_timing.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"

QNAN_PTR_TAG = 0x7FF8


def unbox_ptr_guarded(word: int) -> int | None:
    if (word >> 48) != QNAN_PTR_TAG:
        return None
    return word & ((1 << 48) - 1)


def main() -> None:
    boxed = (QNAN_PTR_TAG << 48) | 0x12345678
    for _ in range(5):
        assert unbox_ptr_guarded(boxed) == 0x12345678

    guarded_confused = unbox_ptr_guarded(0x3FF0_0000_0000_0000)  # float 1.0
    assert guarded_confused is None
    assert hashlib.sha256(boxed.to_bytes(8, "big")).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
