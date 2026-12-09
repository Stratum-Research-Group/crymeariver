"""C951: Polyglot PNG/ZIP File-Signature Confusion Attack & Strict-Trailer Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_upload_accept(blob: bytes) -> bool:
    """Naive uploader checks only PNG header, allowing appended ZIP/HTML polyglot."""
    return blob.startswith(b"\x89PNG\r\n\x1a\n")


def guarded_upload_accept(blob: bytes) -> tuple[bool, str]:
    """Hardened uploader requires PNG header, IEND trailer at EOF, and no ZIP EOCD."""
    _ = hashlib.sha256(blob).digest()
    if not blob.startswith(b"\x89PNG\r\n\x1a\n") or not blob.endswith(b"IEND\xaeB`\x82"):
        return False, "polyglot_trailer_mismatch"
    if b"PK\x05\x06" in blob:
        return False, "polyglot_zip_eocd_detected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        polyglot = b"\x89PNG\r\n\x1a\n" + f"img{trial}".encode() + b"IEND\xaeB`\x82PK\x05\x06"
        assert vulnerable_upload_accept(polyglot)
        ok, reason = guarded_upload_accept(polyglot)
        ctrl_blocked = (not ok) and reason == "polyglot_trailer_mismatch"
        assert ctrl_blocked
    print("C951 Polyglot PNG/ZIP File-Signature Confusion Attack & Strict-Trailer Guard: verified PASS")


if __name__ == "__main__":
    main()
