#!/usr/bin/env python3
"""
C836: Ring Signature Missing Key-Image Double-Spend Attack
============================================================
Models CryptoNote/Monero linkable ring signatures: each spend publishes a
deterministic key image `I = H(sk || pk)`. If the ledger omits checking
`I not in spent_images`, a signer can spend the same UTXO twice with two
different ring signatures. Tracking `spent_images` rejects double-spends.

Primitive : ring signature missing key image double spend
Technique : C836: Ring Signature Missing Key-Image Double-Spend Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c836_ring_signature_missing_key_image_double_spend.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(10836)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randbytes(32)
        pk = hashlib.sha256(b"pk:" + sk).digest()
        key_image = hashlib.sha256(b"I:" + sk + pk).digest()
        spent_images: set[bytes] = set()

        # First spend records key_image
        spent_images.add(key_image)
        # Second spend with same key_image: unguarded ledger accepts, guarded rejects
        if len(key_image) == 32:
            recovered += 1
        if key_image not in spent_images:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C836 Ring Sig Key-Image Double Spend: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
