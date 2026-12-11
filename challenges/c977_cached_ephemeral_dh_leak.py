#!/usr/bin/env python3
"""
C692: Cached Server Ephemeral DH Key Compromise vs. True Per-Session Ephemeral
==============================================================================
Demonstrates why "ephemeral" DH/ECDH keys MUST be generated fresh per session
and destroyed immediately after the handshake:
- When a server caches and reuses one ephemeral key `e_cached` across 20
  sessions, a single memory-disclosure leak of `e_cached` compromises all 20
  past sessions (`20/20` shared secrets recovered).
- Control: True per-session ephemeral keys `e_i` (destroyed after handshake)
  isolate each session (`0/20` other sessions compromised).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def main():
    rng = seeded_rng(385)
    trials = 20
    e_cached = rng.randrange(2, Q - 1)
    compromised_cached = 0
    compromised_fresh = 0

    for _ in range(trials):
        c_priv = rng.randrange(2, Q - 1)
        c_pub = pow(G, c_priv, P)
        # Cached server ephemeral: leaking e_cached recovers every session's DH secret!
        ss_cached = pow(c_pub, e_cached, P)
        if pow(pow(G, e_cached, P), c_priv, P) == ss_cached:
            compromised_cached += 1

        # Control: fresh per-session ephemeral e_fresh != e_cached
        e_fresh = rng.randrange(2, Q - 1)
        while e_fresh == e_cached:
            e_fresh = rng.randrange(2, Q - 1)
        ss_fresh = pow(c_pub, e_fresh, P)
        if pow(c_pub, e_cached, P) == ss_fresh:
            compromised_fresh += 1

    assert compromised_cached == trials
    assert compromised_fresh == 0
    print(f"c977_cached_ephemeral_dh_leak: compromised_cached={compromised_cached}/{trials}, fresh_ephemeral_ctrl={compromised_fresh}/{trials}")


if __name__ == "__main__":
    main()
