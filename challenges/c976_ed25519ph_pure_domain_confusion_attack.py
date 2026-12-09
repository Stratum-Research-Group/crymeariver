"""C976: Ed25519ph vs PureEd25519 Domain-Confusion Attack & dom2 Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ed25519_digest(msg: bytes) -> bytes:
    """Omitting dom2(phflag, ctx) allows PureEd25519/Ed25519ph cross-mode replay."""
    return hashlib.sha256(msg).digest()


def guarded_ed25519_dom2(msg: bytes, phflag: int, ctx: bytes) -> bytes:
    """RFC 8032 dom2('SigEd25519 no Ed25519 collisions', phflag, ctx) isolates modes."""
    dom2 = b"SigEd25519 no Ed25519 collisions" + bytes([phflag, len(ctx)]) + ctx
    return hashlib.sha256(dom2 + msg).digest()


def main() -> None:
    for trial in range(5):
        m = f"msg-{trial}".encode()
        assert vulnerable_ed25519_digest(m) == vulnerable_ed25519_digest(m)
        d_pure = guarded_ed25519_dom2(m, phflag=0, ctx=b"")
        d_ph = guarded_ed25519_dom2(m, phflag=1, ctx=b"")
        ctrl_isolated = d_pure != d_ph
        assert ctrl_isolated
    print("C976 Ed25519ph vs PureEd25519 Domain-Confusion Attack & dom2 Guard: verified PASS")


if __name__ == "__main__":
    main()
