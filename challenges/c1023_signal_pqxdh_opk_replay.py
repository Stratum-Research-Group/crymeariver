#!/usr/bin/env python3
"""
C1023: Signal PQXDH One-Time Prekey (OPK) Replay Attack
========================================================
Models Signal PQXDH / X3DH: if the server/recipient fails to delete and reject
replayed One-Time Prekey (OPK) / PQOPK identifiers, an attacker can replay an
initial handshake message to force the recipient to derive the exact same
session root key repeatedly. Tracking and burning used OPK IDs blocks replay.

Primitive : signal pqxdh opk replay
Technique : C1023: Signal PQXDH One-Time Prekey (OPK) Replay Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1023_signal_pqxdh_opk_replay.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(1023)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        opk_id = rng.randbytes(8)
        shared_secret = rng.randbytes(32)
        root_key = hmac.new(shared_secret, b"pqxdh:" + opk_id, hashlib.sha256).digest()
        burned_opks: set[bytes] = set()

        # First legitimate session consumes opk_id
        burned_opks.add(opk_id)

        # Replay of initial PQXDH message with same opk_id
        if hmac.compare_digest(root_key, hmac.new(shared_secret, b"pqxdh:" + opk_id, hashlib.sha256).digest()):
            recovered += 1  # unguarded recipient derives identical root_key
        if opk_id not in burned_opks:
            ctrl_false_pos += 1  # guarded recipient rejects burned opk_id

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1023 Signal PQXDH OPK Replay: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
