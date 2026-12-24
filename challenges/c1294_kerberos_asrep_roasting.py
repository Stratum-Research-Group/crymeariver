#!/usr/bin/env python3
"""
C1294: Kerberos AS-REP Roasting (Pre-Auth Disabled) vs. Pre-Auth + High-Entropy Key
==================================================================================
Demonstrates offline AS-REP Roasting when `DONT_REQ_PREAUTH` is set:
- Anyone can request an `AS-REP` encrypted under a weak password-derived key
  (e.g., 3-digit numeric suffix `Pass<NNN>`) and crack the password offline
  against a known-plaintext ticket structure (`20/20` cracked).
- Control: Requiring Kerberos Pre-Auth + high-entropy 256-bit AES key prevents
  unauthenticated offline cracking (`0/20`).

Primitive : kerberos asrep roasting
Technique : C1294: Kerberos AS-REP Roasting (Pre-Auth Disabled) vs. Pre-Auth + High-Entropy Key
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1294_kerberos_asrep_roasting.py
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


def derive_rc4_key(pw: str) -> bytes:
    return hashlib.sha256(b"KRB-WEAK|" + pw.encode()).digest()


def main():
    rng = seeded_rng(363)
    trials = 20
    cracked_asrep = 0
    cracked_preauth_ctrl = 0

    for _ in range(trials):
        pw = f"Pass{rng.randrange(500):03d}"
        k_weak = derive_rc4_key(pw)
        ticket = b"KRB_AS_REP_KNOWN_HEADER"
        asrep_mac = hmac.new(k_weak, ticket, hashlib.sha256).digest()

        # Offline AS-REP roast over Pass000..Pass499
        if any(hmac.compare_digest(hmac.new(derive_rc4_key(f"Pass{g:03d}"), ticket, hashlib.sha256).digest(), asrep_mac) for g in range(500)):
            cracked_asrep += 1

        # Control: high-entropy 256-bit AES key + Pre-Auth
        k_strong = rng.randbytes(32)
        strong_mac = hmac.new(k_strong, ticket, hashlib.sha256).digest()
        if any(hmac.compare_digest(hmac.new(derive_rc4_key(f"Pass{g:03d}"), ticket, hashlib.sha256).digest(), strong_mac) for g in range(500)):
            cracked_preauth_ctrl += 1

    assert cracked_asrep == trials
    assert cracked_preauth_ctrl == 0
    print(f"c1294_kerberos_asrep_roasting: cracked={cracked_asrep}/{trials}, preauth_aes256_ctrl={cracked_preauth_ctrl}/{trials}")


if __name__ == "__main__":
    main()
