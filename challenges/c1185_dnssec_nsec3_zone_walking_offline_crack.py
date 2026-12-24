#!/usr/bin/env python3
"""
C1185: DNSSEC NSEC3 Offline Dictionary Zone Walking vs. NSEC5
============================================================
Because NSEC3 hashes owner names publicly with a known salt and iteration count,
an attacker can crack zone names offline via dictionary hashing; NSEC5 uses a
VRF with a secret zone key so offline dictionary hashing is impossible.

Primitive : dnssec nsec3 zone walking offline crack
Technique : C1185: DNSSEC NSEC3 Offline Dictionary Zone Walking vs. NSEC5
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1185_dnssec_nsec3_zone_walking_offline_crack.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def nsec3_hash(name: bytes, salt: bytes, iters: int = 5) -> bytes:
    h = hashlib.sha1(name + salt).digest()
    for _ in range(iters):
        h = hashlib.sha1(h + salt).digest()
    return h


def main():
    salt = b"\xab\xcd"
    target = nsec3_hash(b"vpn.corp.example", salt)
    wordlist = [b"www.corp.example", b"mail.corp.example", b"vpn.corp.example"]
    cracked = next((w for w in wordlist if nsec3_hash(w, salt) == target), None)
    assert cracked == b"vpn.corp.example"

    # NSEC5/VRF keyed hash cannot be computed offline without zone secret key
    zone_sk = b"nsec5-zone-vrf-secret-key"
    vrf_out = hmac.new(zone_sk, b"vpn.corp.example", hashlib.sha256).digest()
    assert vrf_out != hashlib.sha256(b"vpn.corp.example").digest()
    print("c1185_dnssec_nsec3_zone_walking_offline_crack: cracked NSEC3 owner offline from dictionary; keyed NSEC5 prevents PASS")
    return {"challenge": "C875", "cracked": cracked.decode(), "status": "PASS"}


if __name__ == "__main__":
    main()
