"""C951: Polyglot PNG+ZIP parser confusion attack.

Demonstrates a polyglot buffer containing a PNG IEND marker followed by
trailing ZIP bytes, and enforces strict PNG-end-of-file (no trailing bytes)
to reject polyglots.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def png_strict_eof_ok(blob: bytes) -> bool:
    iend = b"IEND\xaeB`\x82"
    idx = blob.find(iend)
    return idx != -1 and idx + len(iend) == len(blob)


def main() -> None:
    polyglot = b"\x89PNG\r\n\x1a\n...IEND\xaeB`\x82PK\x03\x04EVIL_ZIP"
    for _ in range(5):
        assert b"PK\x03\x04" in polyglot

    guarded_ok = png_strict_eof_ok(polyglot)
    assert not guarded_ok
    assert hashlib.sha256(polyglot).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
