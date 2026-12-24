#!/usr/bin/env python3
"""
C1367: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry
====================================================================
Across 5 seeds, signs TUF timestamp metadata with Ed25519 (via cryptography)
whose `expires` timestamp is in the past, demonstrating that a client omitting
expiration checks accepts frozen stale metadata (`5/5`), contrasted with strict
timestamp-expiry enforcement negative control (`0/5`).

Primitive : tuf freeze attack missing timestamp exp
Technique : C1367: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1367_tuf_freeze_attack_missing_timestamp_exp.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import json

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

KIND = "attack"
SCALE = "library"
SEEDS = (541, 542, 543, 544, 545)


def verify_tuf_timestamp(
    pub: Ed25519PublicKey,
    meta: bytes,
    sig: bytes,
    now_ts: int,
    *,
    enforce_expiry: bool,
) -> bool:
    try:
        pub.verify(sig, meta)
    except InvalidSignature:
        return False
    parsed = json.loads(meta)
    if enforce_expiry and int(parsed["expires"]) <= now_ts:
        return False
    return True


def main() -> None:
    freeze_accepted = 0
    expiry_ctrl_accepted = 0
    now_ts = 1765180000

    for seed in SEEDS:
        sk = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(f"tuf-ts-{seed}".encode()).digest())
        pk = sk.public_key()
        meta = json.dumps({"_type": "timestamp", "version": seed, "expires": now_ts - 3600 * seed}).encode()
        sig = sk.sign(meta)

        if verify_tuf_timestamp(pk, meta, sig, now_ts, enforce_expiry=False):
            freeze_accepted += 1
        if verify_tuf_timestamp(pk, meta, sig, now_ts, enforce_expiry=True):
            expiry_ctrl_accepted += 1

    assert freeze_accepted == len(SEEDS), f"Expected 5/5 freeze acceptances, got {freeze_accepted}"
    assert expiry_ctrl_accepted == 0, f"Expiry check must reject stale timestamp, got {expiry_ctrl_accepted}"
    print(f"c1367_tuf_freeze_attack_missing_timestamp_exp: freeze={freeze_accepted}/5, expiry_ctrl={expiry_ctrl_accepted}/5 PASS")


if __name__ == "__main__":
    main()
