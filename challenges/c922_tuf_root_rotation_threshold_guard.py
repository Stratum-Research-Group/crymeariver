"""C654: TUF root rotation threshold Ed25519 signature verification.

Verifies TUF root metadata rotation using distinct Ed25519 keyids and
canonicalized root bytes, rejecting duplicate-keyid replay or below-threshold
signatures.
"""

from __future__ import annotations

import hashlib
import json

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

KIND = "model"


def verify_tuf_root_rotation(
    root_meta: dict[str, object],
    keys: dict[str, Ed25519PublicKey],
    sigs: list[tuple[str, bytes]],
    threshold: int,
) -> bool:
    if threshold < 1:
        return False
    canonical = json.dumps(root_meta, sort_keys=True, separators=(",", ":")).encode()
    verified_keyids: set[str] = set()
    for keyid, sig in sigs:
        if keyid in verified_keyids:
            continue
        pub = keys.get(keyid)
        if pub is None:
            continue
        try:
            pub.verify(sig, canonical)
            verified_keyids.add(keyid)
        except InvalidSignature:
            continue
    return len(verified_keyids) >= threshold


def main() -> None:
    k1 = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"tuf-k1").digest())
    k2 = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"tuf-k2").digest())
    keys = {"k1": k1.public_key(), "k2": k2.public_key()}

    root_meta = {"_type": "root", "version": 2, "consistent_snapshot": True}
    canonical = json.dumps(root_meta, sort_keys=True, separators=(",", ":")).encode()
    sigs = [("k1", k1.sign(canonical)), ("k2", k2.sign(canonical))]

    assert verify_tuf_root_rotation(root_meta, keys, sigs, threshold=2)
    # Negative control: duplicate keyid k1 counted once cannot meet threshold=2
    dup_sigs = [("k1", k1.sign(canonical)), ("k1", k1.sign(canonical))]
    assert not verify_tuf_root_rotation(root_meta, keys, dup_sigs, threshold=2)


if __name__ == "__main__":
    main()
