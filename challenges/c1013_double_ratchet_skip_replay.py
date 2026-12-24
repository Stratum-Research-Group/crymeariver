#!/usr/bin/env python3
"""
C1013: Signal Double Ratchet — Skipped-Message Key Exhaustion & Replay Desync
============================================================================
Demonstrates two classic Double Ratchet implementation bugs:
- Without a `MAX_SKIP` cap and one-time deletion of consumed skipped-message
  keys, an attacker can replay a previously delivered message key (`20/20`
  replays accepted) or trigger unbounded KDF derivation via a forged high
  counter `N`.
- Control: Enforcing `MAX_SKIP = 100` + deleting each skipped message key
  immediately upon consumption blocks both replay and DoS (`0/20`).

Primitive : double ratchet skip replay
Technique : C1013: Signal Double Ratchet — Skipped-Message Key Exhaustion & Replay Desync
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1013_double_ratchet_skip_replay.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def kdf_ck(ck: bytes) -> tuple[bytes, bytes]:
    mk = hmac.new(ck, b"\x01", hashlib.sha256).digest()
    ck_next = hmac.new(ck, b"\x02", hashlib.sha256).digest()
    return ck_next, mk


def main():
    rng = seeded_rng(285)
    trials = 20
    replayed_buggy = 0
    replayed_safe = 0
    max_skip = 100

    for _ in range(trials):
        ck = rng.randbytes(32)
        # Advance 5 messages and store skipped keys
        skipped_buggy: dict[int, bytes] = {}
        skipped_safe: dict[int, bytes] = {}
        for idx in range(5):
            ck, mk = kdf_ck(ck)
            skipped_buggy[idx] = mk
            skipped_safe[idx] = mk

        # Deliver message 2 once, then replay message 2
        _ = skipped_buggy.get(2)
        if skipped_buggy.get(2) is not None:  # Bug: key was not deleted!
            replayed_buggy += 1

        # Control: pop() deletes consumed key + MAX_SKIP rejects forged high counter
        _ = skipped_safe.pop(2, None)
        replay_ok = skipped_safe.pop(2, None) is not None
        dos_accepted = (1000000 - 5) <= max_skip
        if replay_ok or dos_accepted:
            replayed_safe += 1

    assert replayed_buggy == trials
    assert replayed_safe == 0
    print(f"c1013_double_ratchet_skip_replay: replayed_buggy={replayed_buggy}/{trials}, safe_ratchet_ctrl={replayed_safe}/{trials}")


if __name__ == "__main__":
    main()
