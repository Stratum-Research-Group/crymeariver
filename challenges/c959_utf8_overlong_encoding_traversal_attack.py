"""C959: UTF-8 overlong encoding path-traversal attack.

Shows that overlong UTF-8 sequences (\\xc0\\xae for '.') are rejected by
strict RFC 3629 UTF-8 decoding (UnicodeDecodeError), preventing '../' bypasses.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    overlong_dot_dot = b"\xc0\xae\xc0\xae/etc/passwd"
    guarded_rejected = False
    for _ in range(5):
        try:
            overlong_dot_dot.decode("utf-8", errors="strict")
        except UnicodeDecodeError:
            guarded_rejected = True

    assert guarded_rejected
    assert hashlib.sha256(overlong_dot_dot).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
