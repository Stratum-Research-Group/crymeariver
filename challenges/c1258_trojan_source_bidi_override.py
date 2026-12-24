"""C1258: Trojan Source Unicode BiDi override (U+202E) attack.

Detects Trojan Source bidirectional control characters (U+202A..U+202E,
U+2066..U+2069) in source text so hidden control-flow reversals are rejected.

Primitive : trojan source bidi override
Technique : C1258: Trojan Source Unicode BiDi override (U+202E) attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1258_trojan_source_bidi_override.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"

BIDI_CONTROLS = set(range(0x202A, 0x202F)) | set(range(0x2066, 0x206A))


def has_bidi_control(src: str) -> bool:
    return any(ord(ch) in BIDI_CONTROLS for ch in src)


def main() -> None:
    evil_src = "access = 'user'\u202e # 'admin' if is_admin"
    for _ in range(5):
        assert has_bidi_control(evil_src)

    guarded_clean = not has_bidi_control("access = 'user'")
    assert guarded_clean
    assert hashlib.sha256(evil_src.encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
