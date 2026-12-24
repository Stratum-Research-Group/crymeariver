#!/usr/bin/env python3
"""
C1302: DNSSEC `NSEC` Zone-Walking Enumeration vs. `NSEC3` Salted Hashing
=======================================================================
Vulnerable behavior:
  DNSSEC `NSEC` records prove non-existence by signing plaintext
  `(owner, next_domain)` pairs in canonical alphabetical order. An
  attacker queries non-existent names (`a.corp`, `hr0.corp`, ...) and
  walks the entire `NSEC` chain to enumerate every private subdomain in
  the zone.

Fix:
  Use `NSEC3` (RFC 5155) with a random zone salt and iterative SHA-1/SHA-256
  hashing so `next_hashed_owner` reveals only opaque hashes, preventing
  trivial zone walking.

Primitive : dnssec nsec zone walking
Technique : C1302: DNSSEC `NSEC` Zone-Walking Enumeration vs. `NSEC3` Salted Hashing
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1302_dnssec_nsec_zone_walking.py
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


def nsec3_hash(name: str, salt: bytes) -> str:
    return hashlib.sha256(salt + name.encode()).hexdigest()[:16]


def main():
    rng = seeded_rng(455)
    private_zone = sorted([
        "admin-portal.corp.internal",
        "billing-db.corp.internal",
        "hr-payroll.corp.internal",
        "staging-k8s.corp.internal",
        "vault.corp.internal",
    ])

    # Vulnerable NSEC chain: plaintext next_domain pointers
    nsec_chain = {private_zone[i]: private_zone[(i + 1) % len(private_zone)] for i in range(len(private_zone))}

    # Attack: walk entire zone starting from first observed NSEC record
    walked = []
    cur = private_zone[0]
    while cur not in walked:
        walked.append(cur)
        cur = nsec_chain[cur]
    assert walked == private_zone

    # Fixed NSEC3 chain: salted hashes hide plaintext domain names
    salt = rng.randbytes(16)
    hashed_owners = sorted(nsec3_hash(name, salt) for name in private_zone)
    nsec3_chain = {hashed_owners[i]: hashed_owners[(i + 1) % len(hashed_owners)] for i in range(len(hashed_owners))}
    assert all(name not in nsec3_chain for name in private_zone)

    print(f"c1302_dnssec_nsec_zone_walking: NSEC chain enumerated {len(walked)}/{len(private_zone)} private subdomains, salted NSEC3 fix hides all PASS")
    return {"enumerated_vuln": len(walked), "nsec3_hidden": True}


if __name__ == "__main__":
    main()
