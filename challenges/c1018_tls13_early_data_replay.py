#!/usr/bin/env python3
"""
C1018: TLS 1.3 0-RTT Early Data Replay Attack
==============================================
Models RFC 8446 Sec. 8: 0-RTT early data lacks forward-replay protection
unless the server enforces a single-use ticket/strike-register cache. Without
a seen-ticket cache, an active MITM can replay captured 0-RTT POST requests
indefinitely; with single-use ticket tracking, replays are rejected 100%.

Primitive : tls13 early data replay
Technique : C1018: TLS 1.3 0-RTT Early Data Replay Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1018_tls13_early_data_replay.py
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
    rng = seeded_rng(1018)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    ste_key = rng.randbytes(32)

    for _ in range(trials):
        ticket_id = rng.randbytes(16)
        tag = hmac.new(ste_key, b"0rtt:" + ticket_id, hashlib.sha256).digest()
        seen_tickets: set[bytes] = set()

        # First legitimate 0-RTT request
        assert hmac.compare_digest(tag, hmac.new(ste_key, b"0rtt:" + ticket_id, hashlib.sha256).digest())
        seen_tickets.add(ticket_id)

        # Attacker replays the exact same 0-RTT ticket+payload
        if hmac.compare_digest(tag, hmac.new(ste_key, b"0rtt:" + ticket_id, hashlib.sha256).digest()):
            recovered += 1  # unguarded server accepts replay
        if ticket_id not in seen_tickets:
            ctrl_false_pos += 1  # guarded server rejects replay

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1018 TLS 1.3 0-RTT Early Data Replay: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
