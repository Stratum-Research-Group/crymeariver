#!/usr/bin/env python3
"""
C1366: Sigstore Fulcio/Rekor Missing Transparency-Log Inclusion Proof
==================================================================
Across 5 seeds, signs an artifact with an ephemeral Fulcio-issued Ed25519 key
(via `cryptography`) without logging the entry in the Rekor RFC 6962 Merkle
tree, demonstrating that a verifier checking only the Ed25519 signature accepts
unlogged rogue signatures (`5/5`), whereas requiring a valid RFC 6962 Rekor
Merkle inclusion proof against the checkpoint root rejects them (`0/5`).

Primitive : sigstore fulcio rekor missing inclusion
Technique : C1366: Sigstore Fulcio/Rekor Missing Transparency-Log Inclusion Proof
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1366_sigstore_fulcio_rekor_missing_inclusion.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

KIND = "attack"
SCALE = "library"
SEEDS = (540, 541, 542, 543, 544)


def rfc6962_merkle_root(leaf: bytes, proof: list[tuple[bytes, str]]) -> bytes:
    cur = hashlib.sha256(b"\x00" + leaf).digest()
    for sib, side in proof:
        if side == "L":
            cur = hashlib.sha256(b"\x01" + sib + cur).digest()
        else:
            cur = hashlib.sha256(b"\x01" + cur + sib).digest()
    return cur


def verify_sigstore_bundle(
    pub: Ed25519PublicKey,
    artifact: bytes,
    sig: bytes,
    rekor_root: bytes,
    inclusion_proof: list[tuple[bytes, str]] | None,
    *,
    require_rekor: bool,
) -> bool:
    try:
        pub.verify(sig, artifact)
    except InvalidSignature:
        return False
    if not require_rekor:
        return True
    if inclusion_proof is None:
        return False
    entry_leaf = hashlib.sha256(pub.public_bytes_raw() + sig + artifact).digest()
    return rfc6962_merkle_root(entry_leaf, inclusion_proof) == rekor_root


def main() -> None:
    unlogged_accepted = 0
    rekor_ctrl_accepted = 0
    rekor_root = hashlib.sha256(b"rekor-checkpoint-root-v1").digest()

    for seed in SEEDS:
        sk = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(f"fulcio-eph-{seed}".encode()).digest())
        pub = sk.public_key()
        artifact = hashlib.sha256(f"release-tarball-{seed}".encode()).digest()
        sig = sk.sign(artifact)
        forged_proof = [(hashlib.sha256(f"sib-{seed}".encode()).digest(), "R")]

        if verify_sigstore_bundle(pub, artifact, sig, rekor_root, None, require_rekor=False):
            unlogged_accepted += 1
        if verify_sigstore_bundle(pub, artifact, sig, rekor_root, forged_proof, require_rekor=True):
            rekor_ctrl_accepted += 1

    assert unlogged_accepted == len(SEEDS)
    assert rekor_ctrl_accepted == 0
    print(f"c540_sigstore_fulcio_rekor_inclusion_bypass: unlogged={unlogged_accepted}/5, rekor_ctrl={rekor_ctrl_accepted}/5 PASS")


if __name__ == "__main__":
    main()
