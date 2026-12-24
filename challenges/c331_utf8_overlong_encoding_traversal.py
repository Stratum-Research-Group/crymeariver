"""C331: UTF-8 overlong encoding path-traversal attack.

Shows that overlong UTF-8 sequences (\\xc0\\xae for '.') are rejected by
strict RFC 3629 UTF-8 decoding (UnicodeDecodeError), preventing '../' bypasses.

Primitive : utf8 overlong encoding traversal
Technique : C331: UTF-8 overlong encoding path-traversal attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c331_utf8_overlong_encoding_traversal.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def main() -> None:
    overlong_dot_dot = b"\xc0\xae\xc0\xae/etc/passwd"
    guarded_rejected = False
    for _ in range(5):
        try:
            overlong_dot_dot.decode("utf-8", errors="strict")
        except UnicodeDecodeError:
            guarded_rejected = True

    assert guarded_rejected
    assert b"../etc/passwd".decode("utf-8", errors="strict") == "../etc/passwd"
if __name__ == "__main__":
    main()
