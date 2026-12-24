#!/usr/bin/env python3
"""
C955: PQ3 Hybrid Ratchet Epoch-Desync Key-Derivation Attack
===========================================================
Models Apple PQ3 / hybrid PQ+ECDH ratchet epoch binding: if a receiver
derives the message key without binding `epoch_id` into the KDF context,
an attacker can replay a message from epoch `e` into epoch `e + delta` and
have it decrypt under the wrong epoch. Binding `epoch_id` into HKDF/HMAC
context rejects cross-epoch replays 100%.

Primitive : pq3 ratchet desync guard
Technique : C955: PQ3 Hybrid Ratchet Epoch-Desync Key-Derivation Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c955_pq3_ratchet_desync_guard.py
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


def derive_epoch_key_vuln(rk: bytes) -> bytes:
    return hmac.new(rk, b"pq3-msg-key", hashlib.sha256).digest()


def derive_epoch_key_strict(rk: bytes, epoch: int) -> bytes:
    return hmac.new(rk, b"pq3-msg-key:" + epoch.to_bytes(8, "big"), hashlib.sha256).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10955)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        rk = rng.randbytes(32)
        epoch_sent = rng.randint(1, 50)
        epoch_recv = epoch_sent + rng.choice((1, 2, 3))

        k_sent = derive_epoch_key_vuln(rk)
        k_recv = derive_epoch_key_vuln(rk)
        if k_sent == k_recv:
            recovered += 1
        if derive_epoch_key_strict(rk, epoch_sent) == derive_epoch_key_strict(rk, epoch_recv):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C955 PQ3 Ratchet Desync Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
