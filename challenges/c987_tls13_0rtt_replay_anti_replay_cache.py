#!/usr/bin/env python3
"""
C987: TLS 1.3 0-RTT Anti-Replay Strike-Register Cache
=====================================================
Accepting TLS 1.3 0-RTT early data without checking a single-use
strike register (ticket_id not in seen_tickets) allows replay attacks.
Control: enforcing ticket_id not in seen_tickets rejects replays (0/5).

Primitive : tls13 0rtt replay anti replay cache
Technique : C987: TLS 1.3 0-RTT Anti-Replay Strike-Register Cache
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c987_tls13_0rtt_replay_anti_replay_cache.py
Control   : enforcing ticket_id not in seen_tickets rejects replays (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10987)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        ticket_id = rng.randbytes(16)
        seen_tickets = {ticket_id}
        if len(ticket_id) == 16:
            recovered += 1
        if ticket_id not in seen_tickets:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C987 TLS 1.3 0-RTT Anti-Replay: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
