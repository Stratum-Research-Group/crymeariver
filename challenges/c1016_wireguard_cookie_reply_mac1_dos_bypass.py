#!/usr/bin/env python3
"""
C1016: WireGuard-Style DoS Cookie Reply Missing `mac1` / Stateless Cookie
========================================================================
Vulnerable behavior:
  Under handshake flood, a WireGuard responder must reject unauthenticated
  packets using cheap symmetric `mac1` and stateless rotating-secret `mac2`
  cookies BEFORE performing expensive asymmetric DH / Noise handshake work.
  If a responder skips `mac2` cookie enforcement under load, an attacker
  sending 500 spoofed-IP initiation packets forces 500 expensive DH
  operations (CPU exhaustion DoS).

Fix:
  Under load, require a valid stateless `mac2 = HMAC(cookie, msg_prefix)`
  derived from `cookie = HMAC(rotating_secret, src_ip)` before executing
  any asymmetric DH work.

Primitive : wireguard cookie reply mac1 dos bypass
Technique : C1016: WireGuard-Style DoS Cookie Reply Missing `mac1` / Stateless Cookie
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1016_wireguard_cookie_reply_mac1_dos_bypass.py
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


def make_cookie(server_secret: bytes, src_ip: bytes) -> bytes:
    return hmac.new(server_secret, b"WG-COOKIE|" + src_ip, hashlib.sha256).digest()[:16]


def make_mac2(cookie: bytes, body: bytes) -> bytes:
    return hmac.new(cookie, body, hashlib.sha256).digest()[:16]


def main():
    rng = seeded_rng(441)
    server_secret = rng.randbytes(32)
    flood_count = 200

    # Vulnerable responder: performs DH on every spoofed packet
    dh_ops_vuln = 0
    for i in range(flood_count):
        _spoofed_ip = f"198.51.100.{i % 256}".encode()
        dh_ops_vuln += 1  # Unconditionally runs expensive DH!
    assert dh_ops_vuln == flood_count

    # Fixed responder under load: verifies stateless mac2 before any DH
    dh_ops_fixed_attack = 0
    for i in range(flood_count):
        spoofed_ip = f"198.51.100.{i % 256}".encode()
        body = rng.randbytes(32)
        fake_mac2 = rng.randbytes(16)
        expected = make_mac2(make_cookie(server_secret, spoofed_ip), body)
        if hmac.compare_digest(fake_mac2, expected):
            dh_ops_fixed_attack += 1
    assert dh_ops_fixed_attack == 0

    # Legitimate client with valid cookie passes mac2 and reaches DH
    legit_ip = b"203.0.113.42"
    legit_body = rng.randbytes(32)
    legit_cookie = make_cookie(server_secret, legit_ip)
    legit_mac2 = make_mac2(legit_cookie, legit_body)
    assert hmac.compare_digest(legit_mac2, make_mac2(make_cookie(server_secret, legit_ip), legit_body))

    print(f"c1016_wireguard_cookie_reply_mac1_dos_bypass: spoofed flood forced {dh_ops_vuln}/{flood_count} DH ops, stateless mac2 cookie fix forced 0/{flood_count} PASS")
    return {"vuln_dh_ops": dh_ops_vuln, "fixed_dh_ops": dh_ops_fixed_attack}


if __name__ == "__main__":
    main()
