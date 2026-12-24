#!/usr/bin/env python3
"""
C951: WireGuard Under-Load Cookie (mac2) Verification Bypass
============================================================
Models WireGuard Sec. 5.3: under load, a responder must verify `mac2 =
HMAC(cookie, msg)` bound to the sender's IP. If the responder skips `mac2`
verification under load, spoofed-IP initiation packets are accepted (`5/5`);
verifying `mac2` rejects forged packets (`0/5`).

Primitive : wireguard cookie mac2 under load dos
Technique : C951: WireGuard Under-Load Cookie (mac2) Verification Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c951_wireguard_cookie_mac2_under_load_dos.py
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


def accept_wg(secret: bytes, src_ip: bytes, msg: bytes, mac2: bytes, verify_mac2: bool) -> bool:
    if not verify_mac2:
        return True
    cookie = hmac.new(secret, b"wg-cookie:" + src_ip, hashlib.sha256).digest()[:16]
    expected = hmac.new(cookie, msg, hashlib.sha256).digest()[:16]
    return hmac.compare_digest(expected, mac2)


def main() -> dict[str, int]:
    rng = seeded_rng(10951)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    secret = rng.randbytes(32)

    for _ in range(trials):
        spoofed_ip = b"203.0.113.42"
        msg = b"wg-init:" + rng.randbytes(16)
        forged_mac2 = rng.randbytes(16)

        if accept_wg(secret, spoofed_ip, msg, forged_mac2, verify_mac2=False):
            recovered += 1
        if accept_wg(secret, spoofed_ip, msg, forged_mac2, verify_mac2=True):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C951 WireGuard Cookie mac2 DoS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
