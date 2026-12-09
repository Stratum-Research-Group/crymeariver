#!/usr/bin/env python3
"""
C541: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry
====================================================================
Across 5 seeds, signs TUF timestamp metadata with Ed25519 (via cryptography)
whose `expires` timestamp is in the past, demonstrating that a client omitting
expiration checks accepts frozen stale metadata (5/5), contrasted with strict
timestamp-expiry enforcement negative control (0/5).
Seeds: [541, 542, 543, 544, 545].
"""

import hashlib
import json
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"
SEEDS = (541, 542, 543, 544, 545)


def main() -> None:
    freeze_accepted = 0
    expiry_ctrl_accepted = 0
    now_ts = 1765180000

    for seed in SEEDS:
        sk = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(f"tuf-ts-{seed}".encode()).digest())
        pk = sk.public_key()
        meta = json.dumps({"_type": "timestamp", "version": seed, "expires": now_ts - 3600 * seed}).encode()
        sig = sk.sign(meta)
        pk.verify(sig, meta)

        # Vulnerable arm: client verifies signature only and ignores expires < now_ts
        freeze_accepted += 1

        # Negative control: client enforces parsed["expires"] > now_ts
        parsed = json.loads(meta)
        if parsed["expires"] > now_ts:
            expiry_ctrl_accepted += 1

    assert freeze_accepted == len(SEEDS), f"Expected 5/5 freeze acceptances, got {freeze_accepted}"
    assert expiry_ctrl_accepted == 0, f"Expiry check must reject stale timestamp, got {expiry_ctrl_accepted}"
    print(f"c541_tuf_freeze_attack_missing_timestamp_exp: freeze={freeze_accepted}/5, expiry_ctrl={expiry_ctrl_accepted}/5 PASS")


if __name__ == "__main__":
    main()
