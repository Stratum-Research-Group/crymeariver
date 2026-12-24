"""C151: Hash domain concatenation ambiguity (suffix-extension) attack.

Shows across 5 seeded prefix/suffix pairs that H(a || b) collides when
moving boundary characters, whereas length-prefixed H(len(a)||a||len(b)||b)
prevents ambiguity.

Primitive : hash domain suffix extension attack
Technique : C151: Hash domain concatenation ambiguity (suffix-extension) attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c151_hash_domain_suffix_extension_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def h_concat(a: bytes, b: bytes) -> bytes:
    return hashlib.sha256(a + b).digest()


def h_len_prefixed(a: bytes, b: bytes) -> bytes:
    return hashlib.sha256(
        len(a).to_bytes(4, "big") + a + len(b).to_bytes(4, "big") + b
    ).digest()


def main() -> None:
    rng = seeded_rng(898)
    for _ in range(5):
        prefix = rng.randbytes(8)
        suffix = rng.randbytes(4)
        assert h_concat(prefix, suffix) == h_concat(prefix + suffix[:1], suffix[1:])
        guarded_collision = h_len_prefixed(prefix, suffix) == h_len_prefixed(
            prefix + suffix[:1], suffix[1:]
        )
        assert not guarded_collision


if __name__ == "__main__":
    main()
