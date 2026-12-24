#!/usr/bin/env python3
"""
C1020: QUIC Retry Token Forgery / Replay Attack
================================================
Models RFC 9000 Sec. 8.1.4: QUIC Retry tokens must be AEAD-encrypted/MACed
and bound to the client's IP/port and Original Destination Connection ID
(ODCID). If a server only checks token format/length or omits client-IP
binding, an attacker can forge or replay Retry tokens from another IP.

Primitive : quic retry token forgery
Technique : C1020: QUIC Retry Token Forgery / Replay Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1020_quic_retry_token_forgery.py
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


def mint_retry_token(key: bytes, client_ip: bytes, odcid: bytes) -> bytes:
    return hmac.new(key, client_ip + b"|" + odcid, hashlib.sha256).digest()


def verify_retry_vuln(token: bytes) -> bool:
    return len(token) == 32


def verify_retry_strict(key: bytes, client_ip: bytes, odcid: bytes, token: bytes) -> bool:
    expected = mint_retry_token(key, client_ip, odcid)
    return hmac.compare_digest(expected, token)


def main() -> dict[str, int]:
    rng = seeded_rng(1020)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    key = rng.randbytes(32)

    for _ in range(trials):
        odcid = rng.randbytes(8)
        victim_ip = b"192.0.2.10"
        attacker_ip = b"198.51.100.99"
        stolen_token = mint_retry_token(key, victim_ip, odcid)

        if verify_retry_vuln(stolen_token):
            recovered += 1
        if verify_retry_strict(key, attacker_ip, odcid, stolen_token):
            ctrl_false_pos += 1
        assert verify_retry_strict(key, victim_ip, odcid, stolen_token)

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1020 QUIC Retry Token Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
