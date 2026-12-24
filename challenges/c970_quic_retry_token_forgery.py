#!/usr/bin/env python3
"""
C970: QUIC Retry Token Client-IP Binding Bypass
===============================================
Models RFC 9000 Sec. 8.1.4: if a QUIC server verifies only the Retry token
MAC over `ODCID` without binding `client_ip`, an attacker can replay a
captured token from `attacker_ip != victim_ip` (`5/5` bypasses). Binding
`client_ip` into the HMAC rejects cross-IP replay (`0/5`).

Primitive : quic retry token forgery
Technique : C970: QUIC Retry Token Client-IP Binding Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c970_quic_retry_token_forgery.py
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


def mint_token(key: bytes, ip: bytes, odcid: bytes, bind_ip: bool) -> bytes:
    msg = (ip + b"|" + odcid) if bind_ip else odcid
    return hmac.new(key, msg, hashlib.sha256).digest()[:16]


def main() -> dict[str, int]:
    rng = seeded_rng(10970)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    key = rng.randbytes(32)

    for _ in range(trials):
        odcid = rng.randbytes(8)
        victim_ip = b"192.0.2.10"
        attacker_ip = b"198.51.100.77"

        tok_vuln = mint_token(key, victim_ip, odcid, bind_ip=False)
        if hmac.compare_digest(mint_token(key, attacker_ip, odcid, bind_ip=False), tok_vuln):
            recovered += 1

        tok_strict = mint_token(key, victim_ip, odcid, bind_ip=True)
        if hmac.compare_digest(mint_token(key, attacker_ip, odcid, bind_ip=True), tok_strict):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C970 QUIC Retry Token Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
