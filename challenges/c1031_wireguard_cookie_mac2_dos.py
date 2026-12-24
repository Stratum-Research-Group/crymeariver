#!/usr/bin/env python3
"""
C1031: WireGuard Under-Load Cookie (mac2) Spoofing / DoS Attack
===============================================================
Models WireGuard Sec. 5.3: under load, a responder requires a valid `mac2`
bound to the sender's IP/port (`HMAC(cookie, msg_without_mac2)`). If a
responder skips `mac2` verification under load, an attacker can flood
handshake initiations with spoofed source IPs, exhausting DH CPU; enforcing
`mac2` verification rejects unauthenticated floods without expensive DH.

Primitive : wireguard cookie mac2 dos
Technique : C1031: WireGuard Under-Load Cookie (mac2) Spoofing / DoS Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1031_wireguard_cookie_mac2_dos.py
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


def make_cookie(secret: bytes, src_ip: bytes) -> bytes:
    return hmac.new(secret, b"wg-cookie:" + src_ip, hashlib.sha256).digest()[:16]


def accept_under_load_vuln(msg: bytes, mac2: bytes) -> bool:
    return len(msg) > 0


def accept_under_load_strict(secret: bytes, src_ip: bytes, msg: bytes, mac2: bytes) -> bool:
    cookie = make_cookie(secret, src_ip)
    expected = hmac.new(cookie, msg, hashlib.sha256).digest()[:16]
    return hmac.compare_digest(expected, mac2)


def main() -> dict[str, int]:
    rng = seeded_rng(1031)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    secret = rng.randbytes(32)

    for _ in range(trials):
        spoofed_ip = b"203.0.113.55"
        msg = b"wg-init:" + rng.randbytes(16)
        forged_mac2 = rng.randbytes(16)

        if accept_under_load_vuln(msg, forged_mac2):
            recovered += 1
        if accept_under_load_strict(secret, spoofed_ip, msg, forged_mac2):
            ctrl_false_pos += 1

        real_cookie = make_cookie(secret, spoofed_ip)
        real_mac2 = hmac.new(real_cookie, msg, hashlib.sha256).digest()[:16]
        assert accept_under_load_strict(secret, spoofed_ip, msg, real_mac2)

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1031 WireGuard Cookie mac2 DoS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
