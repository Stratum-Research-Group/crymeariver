"""C991: CBC-MAC Variable-Length Message Extension Attack & Length-Prefix Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def _toy_cbc_mac(key: bytes, blocks: list[bytes]) -> bytes:
    state = b"\x00" * 16
    for blk in blocks:
        xored = bytes(a ^ b for a, b in zip(state, blk, strict=True))
        state = hashlib.sha256(key + xored).digest()[:16]
    return state


def guarded_length_prefixed_cbc_mac(key: bytes, blocks: list[bytes]) -> bytes:
    """Prepending block count prevents variable-length CBC-MAC extension."""
    len_blk = len(blocks).to_bytes(16, "big")
    return _toy_cbc_mac(key, [len_blk, *blocks])


def main() -> None:
    key = b"cbc-mac-key-16bb"
    for trial in range(5):
        m1 = [f"block1-{trial}".ljust(16, " ").encode()]
        m2 = [f"block2-{trial}".ljust(16, " ").encode()]
        t1 = _toy_cbc_mac(key, m1)
        t2 = _toy_cbc_mac(key, m2)
        forged_blk = bytes(a ^ b for a, b in zip(m2[0], t1, strict=True))
        assert _toy_cbc_mac(key, [*m1, forged_blk]) == t2
        ctrl_blocked = guarded_length_prefixed_cbc_mac(key, [*m1, forged_blk]) != guarded_length_prefixed_cbc_mac(key, m2)
        assert ctrl_blocked
    print("C991 CBC-MAC Variable-Length Message Extension Attack & Length-Prefix Guard: verified PASS")


if __name__ == "__main__":
    main()
