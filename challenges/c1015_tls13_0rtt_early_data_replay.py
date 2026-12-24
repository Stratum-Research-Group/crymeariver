#!/usr/bin/env python3
"""
C1015: TLS 1.3 0-RTT Early-Data Replay Attack vs. Anti-Replay Strike Register
============================================================================
Demonstrates why RFC 8446 Section 8 warns against non-idempotent 0-RTT data:
- A 0-RTT `early_data` flight is encrypted under a PSK derived solely from a
  previous session ticket (no fresh server ephemeral), so a network attacker
  can replay the exact encrypted `POST /transfer` flight (`20/20` replayed).
- Control: Single-use ticket strike register (recording consumed ticket binder
  + rejecting non-idempotent 0-RTT) blocks `100%` of replays (`0/20`).

Primitive : tls13 0rtt early data replay
Technique : C1015: TLS 1.3 0-RTT Early-Data Replay Attack vs. Anti-Replay Strike Register
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1015_tls13_0rtt_early_data_replay.py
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


def make_0rtt_flight(psk: bytes, ticket_id: bytes, payload: bytes) -> tuple[bytes, bytes, bytes]:
    binder = hmac.new(psk, ticket_id + payload, hashlib.sha256).digest()
    return ticket_id, payload, binder


def main():
    rng = seeded_rng(287)
    trials = 20
    replayed_no_guard = 0
    replayed_strike_reg = 0

    for i in range(trials):
        psk = rng.randbytes(32)
        ticket_id = rng.randbytes(16)
        payload = f"POST /transfer?amt=500&id={i}".encode()
        flight = make_0rtt_flight(psk, ticket_id, payload)

        # Vulnerable server: verifies binder only, no anti-replay strike register
        def accept_vulnerable(fl) -> bool:
            tid, pl, bnd = fl
            return hmac.compare_digest(bnd, hmac.new(psk, tid + pl, hashlib.sha256).digest())

        assert accept_vulnerable(flight)
        if accept_vulnerable(flight):  # Replay accepted!
            replayed_no_guard += 1

        # Control: single-use strike register rejects replayed ticket_id
        seen_tickets: set[bytes] = set()

        def accept_safe(fl) -> bool:
            tid, pl, bnd = fl
            if tid in seen_tickets:
                return False
            if not hmac.compare_digest(bnd, hmac.new(psk, tid + pl, hashlib.sha256).digest()):
                return False
            seen_tickets.add(tid)
            return True

        assert accept_safe(flight)
        if accept_safe(flight):
            replayed_strike_reg += 1

    assert replayed_no_guard == trials and replayed_strike_reg == 0
    print(f"c1015_tls13_0rtt_early_data_replay: replayed={replayed_no_guard}/{trials}, strike_register_ctrl={replayed_strike_reg}/{trials}")


if __name__ == "__main__":
    main()
