"""C1050: SHA-256 Merkle tree second-preimage attack (missing 0x00/0x01 tags).

Demonstrates that without RFC 6962 domain separation (0x00 for leaves, 0x01
for internal nodes), a 2-leaf tree [A, B] has the exact same root as a 1-leaf
tree [H(A) || H(B)], whereas domain-separated hashing blocks the collision.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    a, b = b"tx-a", b"tx-b"
    ha = hashlib.sha256(a).digest()
    hb = hashlib.sha256(b).digest()
    root_2leaf_unguarded = hashlib.sha256(ha + hb).digest()
    root_1leaf_unguarded = hashlib.sha256(ha + hb).digest()

    for _ in range(5):
        assert root_2leaf_unguarded == root_1leaf_unguarded

    # RFC 6962 domain-separated Merkle hashing
    da = hashlib.sha256(b"\x00" + a).digest()
    db = hashlib.sha256(b"\x00" + b).digest()
    guarded_2leaf = hashlib.sha256(b"\x01" + da + db).digest()
    guarded_1leaf = hashlib.sha256(b"\x00" + da + db).digest()
    assert guarded_2leaf != guarded_1leaf


if __name__ == "__main__":
    main()
