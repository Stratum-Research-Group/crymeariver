"""C154: BLAKE2s tree-hashing node_depth/node_offset confusion + RFC 7693 KAT.

Verifies RFC 7693 Appendix B BLAKE2s-256("abc") test vector and shows that
binding tree parameters (node_depth, node_offset) separates leaf and
internal-node digests across 5 seeded payloads.

Primitive : blake2s tree node depth confusion attack
Technique : C154: BLAKE2s tree-hashing node_depth/node_offset confusion + RFC 7693 KAT.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c154_blake2s_tree_node_depth_confusion_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import hmac

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    # RFC 7693 Appendix B BLAKE2s-256("abc")
    rfc_expected = bytes.fromhex(
        "508c5e8c327c14e2e1a72ba34eeb452f37458b209ed63a294d999b4c86675982"
    )
    assert hmac.compare_digest(hashlib.blake2s(b"abc").digest(), rfc_expected)

    rng = seeded_rng(1013)
    for idx in range(5):
        data = rng.randbytes(24)
        leaf = hashlib.blake2s(data, fanout=2, depth=2, leaf_size=64, node_depth=0, node_offset=idx).digest()
        parent = hashlib.blake2s(data, fanout=2, depth=2, leaf_size=64, node_depth=1, node_offset=idx).digest()
        guarded_depth_collision = leaf == parent
        assert not guarded_depth_collision


if __name__ == "__main__":
    main()
