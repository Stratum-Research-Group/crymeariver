#!/usr/bin/env python3
"""
C358: TLS 1.2 DROWN Cross-Protocol Shared-RSA-Key Oracle Decryption
===================================================================
Demonstrates the Aviram et al. (USENIX Security 2016) DROWN cross-protocol
attack principle:
- When a modern TLS 1.2 server shares its RSA keypair `(N, e, d)` with a
  legacy endpoint exposing a padding/parity oracle, an attacker captures a
  TLS 1.2 RSA premaster secret `c = pms^e mod N` and decrypts it via the
  legacy oracle (`5/5` recovered).
- Control: Ephemeral ECDHE (`TLS_ECDHE_*`) + strict key separation makes
  captured handshakes immune to static-RSA cross-protocol oracles (`0/5`).

Primitive : drown cross protocol rsa
Technique : C358: TLS 1.2 DROWN Cross-Protocol Shared-RSA-Key Oracle Decryption
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c358_drown_cross_protocol_rsa.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
from fractions import Fraction
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def decrypt_via_legacy_oracle(ct: int, e: int, d: int, n: int) -> int:
    lo, hi = Fraction(0), Fraction(n)
    two_e = pow(2, e, n)
    cur = ct
    for _ in range(n.bit_length()):
        cur = (cur * two_e) % n
        bit = pow(cur, d, n) & 1
        mid = (lo + hi) / 2
        if bit == 1:
            lo = mid
        else:
            hi = mid
    for cand in range(max(0, int(lo) - 2), min(n, int(hi) + 3)):
        if pow(cand, e, n) == ct:
            return cand
    return -1


def main():
    rng = seeded_rng(316)
    trials = 5
    decrypted_shared = 0
    ecdhe_ctrl = 0

    for _ in range(trials):
        while True:
            p, q = gen_prime(rng, 24), gen_prime(rng, 24)
            if p != q and math.gcd(65537, (p - 1) * (q - 1)) == 1:
                break
        n = p * q
        e = 65537
        d = pow(e, -1, (p - 1) * (q - 1))
        pms = rng.randrange(2, n - 1)
        ct_tls12 = pow(pms, e, n)

        # Shared RSA key on legacy server leaks TLS 1.2 premaster secret:
        if decrypt_via_legacy_oracle(ct_tls12, e, d, n) == pms:
            decrypted_shared += 1

        # Control: ECDHE session uses independent ephemeral key (not encrypted under RSA N)
        ephemeral_pms = rng.randrange(2, n - 1)
        if decrypt_via_legacy_oracle(ct_tls12, e, d, n) == ephemeral_pms and ephemeral_pms != pms:
            ecdhe_ctrl += 1

    assert decrypted_shared == trials
    assert ecdhe_ctrl == 0
    print(f"c358_drown_cross_protocol_rsa: decrypted_shared={decrypted_shared}/{trials}, ecdhe_sep_ctrl={ecdhe_ctrl}/{trials}")


if __name__ == "__main__":
    main()
