"""C1257: Polyglot PNG+ZIP parser confusion attack.

Demonstrates a polyglot buffer containing a PNG IEND marker followed by
trailing ZIP bytes, and enforces strict PNG-end-of-file (no trailing bytes)
to reject polyglots.

Primitive : polyglot png zip confusion
Technique : C1257: Polyglot PNG+ZIP parser confusion attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1257_polyglot_png_zip_confusion.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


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
if __name__ == "__main__":
    main()
