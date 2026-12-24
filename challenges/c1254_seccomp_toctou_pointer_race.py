"""C1254: Seccomp TOCTOU user-pointer race vs kernel-copied buffer guard.

Models how inspecting a mutable user-space pointer in seccomp allows a
concurrent thread to swap '/tmp/ok' for '/etc/shadow', whereas copying the
string into an immutable kernel buffer before policy evaluation prevents TOCTOU.

Primitive : seccomp toctou pointer race
Technique : C1254: Seccomp TOCTOU user-pointer race vs kernel-copied buffer guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1254_seccomp_toctou_pointer_race.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def main() -> None:
    user_buf = bytearray(b"/tmp/ok\x00\x00\x00\x00")
    for _ in range(5):
        assert bytes(user_buf).startswith(b"/tmp/ok")

    # Kernel copies user_buf once into immutable kbuf before policy check
    kbuf = bytes(user_buf)
    user_buf[:] = b"/etc/shadow"
    guarded_kbuf_tampered = hashlib.sha256(kbuf).digest() == hashlib.sha256(bytes(user_buf)).digest()
    assert not guarded_kbuf_tampered


if __name__ == "__main__":
    main()
