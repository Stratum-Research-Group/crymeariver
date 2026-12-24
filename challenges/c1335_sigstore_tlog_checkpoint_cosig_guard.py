"""C1335: Sigstore transparency log checkpoint Ed25519 cosignature verification.

Verifies a Sigstore-style checkpoint note (origin, tree size, root hash)
against a threshold of distinct Ed25519 witness cosignatures, and rejects
tampered root hashes or insufficient cosignatures.

Primitive : sigstore tlog checkpoint cosig guard
Technique : C1335: Sigstore transparency log checkpoint Ed25519 cosignature verification.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1335_sigstore_tlog_checkpoint_cosig_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

KIND = "model"
SCALE = "library"


def checkpoint_body(origin: str, tree_size: int, root_hash: bytes) -> bytes:
    return f"{origin}\n{tree_size}\n{root_hash.hex()}\n".encode()


def verify_checkpoint_cosigs(
    origin: str,
    tree_size: int,
    root_hash: bytes,
    witnesses: dict[str, Ed25519PublicKey],
    cosigs: dict[str, bytes],
    threshold: int,
) -> bool:
    if tree_size <= 0 or threshold < 1:
        return False
    body = checkpoint_body(origin, tree_size, root_hash)
    valid = 0
    for wid, sig in cosigs.items():
        pub = witnesses.get(wid)
        if pub is None:
            continue
        try:
            pub.verify(sig, body)
            valid += 1
        except InvalidSignature:
            continue
    return valid >= threshold


def main() -> None:
    w1_priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"w1").digest())
    w2_priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"w2").digest())
    witnesses = {"w1": w1_priv.public_key(), "w2": w2_priv.public_key()}

    root = hashlib.sha256(b"rekor-merkle-root-42").digest()
    body = checkpoint_body("rekor.sigstore.dev", 42, root)
    cosigs = {"w1": w1_priv.sign(body), "w2": w2_priv.sign(body)}

    assert verify_checkpoint_cosigs("rekor.sigstore.dev", 42, root, witnesses, cosigs, threshold=2)
    # Negative controls: tampered root hash and below-threshold cosigs
    bad_root = hashlib.sha256(b"rekor-merkle-root-43").digest()
    assert not verify_checkpoint_cosigs("rekor.sigstore.dev", 42, bad_root, witnesses, cosigs, threshold=2)
    assert not verify_checkpoint_cosigs("rekor.sigstore.dev", 42, root, witnesses, {"w1": cosigs["w1"]}, threshold=2)


if __name__ == "__main__":
    main()
