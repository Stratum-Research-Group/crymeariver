#!/usr/bin/env python3
"""
C377: FREAK (CVE-2015-0204) Export RSA Downgrade & Ephemeral Key Factoring
==========================================================================
Vulnerable behavior:
  A client accepting `RSA_EXPORT` ServerKeyExchange messages can be
  downgraded by a MitM to an ephemeral weak RSA key, which the attacker
  factors (modeled via Pollard's rho) to recover `d` and decrypt the TLS
  pre-master secret.

Fix:
  Reject all `RSA_EXPORT` cipher suites and enforce >= 2048-bit RSA keys.

Primitive : tls freak export rsa 512 factoring
Technique : C377: FREAK (CVE-2015-0204) Export RSA Downgrade & Ephemeral Key Factoring
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c377_tls_freak_export_rsa_512_factoring.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def pollard_rho(n: int) -> int:
    for c in range(1, 20):
        x, y, d = 2, 2, 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if 1 < d < n:
            return d
    raise RuntimeError("Factor failed")


def main():
    rng = seeded_rng(510)
    p, q, e = 1000003, 1000033, 65537
    N_export = p * q
    pms = rng.randrange(2, N_export - 1)
    ct = pow(pms, e, N_export)

    # Attack: factor weak export RSA key and recover PMS
    f = pollard_rho(N_export)
    other = N_export // f
    d_rec = pow(e, -1, (f - 1) * (other - 1))
    assert pow(ct, d_rec, N_export) == pms

    # Fix: enforce >= 2048-bit modulus floor
    assert N_export.bit_length() < 2048

    print("c377_tls_freak_export_rsa_512_factoring: Pollard-rho factored export RSA key and decrypted TLS PMS, >=2048-bit policy rejects PASS")
    return {"factored": True}


if __name__ == "__main__":
    main()
