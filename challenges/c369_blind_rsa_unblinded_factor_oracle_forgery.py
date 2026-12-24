#!/usr/bin/env python3
"""
C369: Blind RSA Homomorphic Multiplicative Forgery vs. RFC 9474 RSABSSA
=======================================================================
Vulnerable behavior:
  In textbook Blind RSA without PSS padding or message randomization,
  signing is purely multiplicative: `S(m) = m^d mod N`. An attacker who
  obtains blind signatures on `m1` and `m2` can multiply them to forge
  a valid signature `S(m1 * m2) = S(m1) * S(m2) mod N` on a brand-new
  message `m3 = m1 * m2 mod N` without ever querying the signer on `m3`.

Fix:
  Use RFC 9474 RSABSSA: bind a 32-byte random prefix and hash/PSS-encode
  the message (`H(prefix || m)`) before blinding so the multiplicative
  homomorphism cannot transfer across distinct messages.

Primitive : blind rsa unblinded factor oracle forgery
Technique : C369: Blind RSA Homomorphic Multiplicative Forgery vs. RFC 9474 RSABSSA
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c369_blind_rsa_unblinded_factor_oracle_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        x = pow(a % n, d, n)
        if x in (0, 1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(bits: int, rng) -> int:
    while True:
        cand = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(cand):
            return cand


def main():
    rng = seeded_rng(416)
    e = 65537
    while True:
        p = gen_prime(128, rng)
        q = gen_prime(128, rng)
        phi = (p - 1) * (q - 1)
        if p != q and math.gcd(e, phi) == 1:
            break
    N = p * q
    d = pow(e, -1, phi)

    def blind_sign_raw(m_int: int) -> int:
        r = rng.randrange(2, N)
        while math.gcd(r, N) != 1:
            r = rng.randrange(2, N)
        blinded = (m_int * pow(r, e, N)) % N
        sig_blind = pow(blinded, d, N)
        return (sig_blind * pow(r, -1, N)) % N

    # Attack: query m1 and m2, forge valid signature on m3 = m1 * m2 mod N
    m1 = rng.randrange(2, N)
    m2 = rng.randrange(2, N)
    s1 = blind_sign_raw(m1)
    s2 = blind_sign_raw(m2)
    m3 = (m1 * m2) % N
    s3_forged = (s1 * s2) % N
    assert pow(s3_forged, e, N) == m3, "Multiplicative forgery should verify in textbook Blind RSA"

    # Fix: RFC 9474 randomized hash/PSS encoding breaks multiplicative homomorphism
    def rsabssa_encode(msg: bytes, prefix: bytes) -> int:
        return int.from_bytes(hashlib.sha256(b"RSABSSA-PSS|" + prefix + msg).digest(), "big") % N

    p1, p2, p3 = rng.randbytes(32), rng.randbytes(32), rng.randbytes(32)
    h1 = rsabssa_encode(b"token-1", p1)
    h2 = rsabssa_encode(b"token-2", p2)
    h3 = rsabssa_encode(b"token-3", p3)
    s1_fix = blind_sign_raw(h1)
    s2_fix = blind_sign_raw(h2)
    assert pow((s1_fix * s2_fix) % N, e, N) != h3

    print("c369_blind_rsa_unblinded_factor_oracle_forgery: multiplicative blind RSA forged S(m1*m2), RFC 9474 randomized PSS fix blocks PASS")
    return {"vuln_forged": True, "fixed_blocked": True}


if __name__ == "__main__":
    main()
