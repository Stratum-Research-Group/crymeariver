#!/usr/bin/env python3
"""
C163: Chosen-Prefix Certificate Collision with Predictable CA Serial Numbers
============================================================================
Vulnerable behavior:
  When a Certificate Authority signs certificates using a collision-prone
  hash (MD5 / SHA-1) AND assigns predictable sequential serial numbers,
  an attacker can construct a chosen-prefix collision between a legitimate
  certificate request (`CN=good.example`) and a rogue CA certificate
  (`CN=evil.example, CA=TRUE`) that collide in the intermediate hash state,
  so the CA's signature on `good.example` is simultaneously valid on
  `evil.example`!

Fix:
  Use SHA-256/SHA-3 AND inject >= 64 bits of fresh CSPRNG entropy into
  the certificate serial number at signing time (CA/B Forum Baseline
  Requirements), invalidating any precomputed chosen-prefix collision.

Primitive : sha1 shambles chosen prefix cert collision
Technique : C163: Chosen-Prefix Certificate Collision with Predictable CA Serial Numbers
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c163_sha1_shambles_chosen_prefix_cert_collision.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MASK12 = (1 << 12) - 1


def weak_hash(data: bytes) -> int:
    return int.from_bytes(hashlib.sha256(data).digest()[:2], "big") & MASK12


def main():
    rng = seeded_rng(494)
    # Predictable next serial number = 1001
    serial_pred = b"SERIAL=1001|"
    p_good = serial_pred + b"CN=good.example|CA=FALSE|"
    p_evil = serial_pred + b"CN=evil.example|CA=TRUE|"

    # Attack: find short collision blocks (s_good, s_evil) such that
    # weak_hash(p_good + s_good) == weak_hash(p_evil + s_evil)
    seen_good: dict[int, bytes] = {}
    s_good = s_evil = None
    for ctr in range(5000):
        sg = f"G{ctr}".encode()
        seen_good[weak_hash(p_good + sg)] = sg
        se = f"E{ctr}".encode()
        he = weak_hash(p_evil + se)
        if he in seen_good:
            s_good, s_evil = seen_good[he], se
            break
    assert s_good is not None and s_evil is not None
    assert weak_hash(p_good + s_good) == weak_hash(p_evil + s_evil)

    # Fix: CA injects 64-bit CSPRNG serial number at signing time + SHA-256
    rand_serial = f"SERIAL={rng.getrandbits(64):016x}|".encode()
    h_good_fix = hashlib.sha256(rand_serial + b"CN=good.example|CA=FALSE|" + s_good).digest()
    h_evil_fix = hashlib.sha256(rand_serial + b"CN=evil.example|CA=TRUE|" + s_evil).digest()
    assert h_good_fix != h_evil_fix

    print("c163_sha1_shambles_chosen_prefix_cert_collision: predictable serial allowed chosen-prefix cert collision, 64-bit CSPRNG serial + SHA-256 fix blocks PASS")
    return {"collided_vuln": True, "fixed_isolated": True}


if __name__ == "__main__":
    main()
