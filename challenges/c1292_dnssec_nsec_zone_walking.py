#!/usr/bin/env python3
"""
C1292: DNSSEC NSEC Cleartext Zone-Walking Enumeration vs. NSEC3 Salted Hashes
============================================================================
Demonstrates why plain DNSSEC NSEC leaks private zone contents:
- NSEC records chain every existing domain name in canonical lexicographical
  order (`a.example -> b.example -> ...`), allowing an attacker to enumerate
  `100%` of private subdomains by following `next_domain` pointers (`10/10`).
- Control: NSEC3 chains salted iterated hashes `H(salt || name)` instead of
  cleartext names, preventing direct cleartext enumeration (`0/10`).

Primitive : dnssec nsec zone walking
Technique : C1292: DNSSEC NSEC Cleartext Zone-Walking Enumeration vs. NSEC3 Salted Hashes
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1292_dnssec_nsec_zone_walking.py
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


def main():
    rng = seeded_rng(347)
    trials = 10
    walked_nsec = 0
    walked_nsec3 = 0

    for t in range(trials):
        names = sorted(f"svc-{rng.randrange(100000):05d}.internal.example" for _ in range(8))
        # Plain NSEC linked list in cleartext
        nsec_chain = {names[i]: names[(i + 1) % len(names)] for i in range(len(names))}
        discovered = []
        cur = names[0]
        for _ in range(len(names)):
            discovered.append(cur)
            cur = nsec_chain[cur]
        if discovered == names:
            walked_nsec += 1

        # Control: NSEC3 salted hash chain exposes only opaque digests
        salt = rng.randbytes(8)
        hashed = sorted(hashlib.sha256(salt + n.encode()).hexdigest()[:20] for n in names)
        nsec3_chain = {hashed[i]: hashed[(i + 1) % len(hashed)] for i in range(len(hashed))}
        if any(n in nsec3_chain for n in names):
            walked_nsec3 += 1

    assert walked_nsec == trials
    assert walked_nsec3 == 0
    print(f"c1292_dnssec_nsec_zone_walking: walked_nsec={walked_nsec}/{trials}, nsec3_ctrl={walked_nsec3}/{trials}")


if __name__ == "__main__":
    main()
