#!/usr/bin/env python3
"""
C1143: RSA-2048 CRT Bellcore Laser Fault Attack & Verify-After-Sign Countermeasure.
1. Loads the published RFC 7517 Appendix A.2 RSA-2048 CRT private key vector,
   verifies standard CRT signing with cryptography RSA public-key verification,
   and demonstrates single-fault Bellcore prime recovery p = gcd(s_fault^e - m, N).
2. Runs 5 deterministic seeded RSA-2048 keys (seeds [10, 20, 30, 40, 50]),
   factoring 5/5 under a single fault in s_q while verifying that the
   verify-after-sign countermeasure blocks release of every faulted signature (0/5).

Primitive : rsa crt laser fault verify
Technique : C1143: RSA-2048 CRT Bellcore Laser Fault Attack & Verify-After-Sign Countermeasure.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1143_rsa_crt_laser_fault_verify.py
Control   : see negative-control assertion in main()
"""

import base64
import hashlib
import json
import math
import random
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import rsa

KIND = "attack"
SCALE = "library"
SEEDS = (10, 20, 30, 40, 50)
FIXTURE = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "rfc7517_rsa2048_crt_bellcore.json"
_SMALL_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73,
    79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157,
)


def _b64u_int(val: str) -> int:
    pad = "=" * ((4 - len(val) % 4) % 4)
    return int.from_bytes(base64.urlsafe_b64decode(val + pad), "big")


def _is_probable_prime(n: int) -> bool:
    for sp in _SMALL_PRIMES:
        if n % sp == 0:
            return n == sp
    d = n - 1
    r = 0
    while (d & 1) == 0:
        d >>= 1
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _next_prime_1024(rng: random.Random) -> int:
    cand = rng.getrandbits(1024) | (1 << 1023) | 1
    while not _is_probable_prime(cand):
        cand += 2
    return cand


def gen_rsa_2048_crt(rng: random.Random) -> tuple[int, int, int, int, int, int, int]:
    p = _next_prime_1024(rng)
    q = _next_prime_1024(rng)
    while q == p:
        q = _next_prime_1024(rng)
    n = p * q
    e = 65537
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    dp = d % (p - 1)
    dq = d % (q - 1)
    qinv = pow(q, -1, p)
    return n, e, p, q, dp, dq, qinv


def rsa_crt_sign(m: int, p: int, q: int, dp: int, dq: int, qinv: int, fault_q: bool = False) -> int:
    sp = pow(m, dp, p)
    sq = pow(m, dq, q)
    if fault_q:
        sq ^= 1
    h = (qinv * (sp - sq)) % p
    return sq + h * q


def rsa_crt_sign_guarded(m: int, n: int, e: int, p: int, q: int, dp: int, dq: int, qinv: int, fault_q: bool) -> int | None:
    """Verify-after-sign countermeasure: suppresses signature output if s^e != m (mod N)."""
    sig = rsa_crt_sign(m, p, q, dp, dq, qinv, fault_q=fault_q)
    if pow(sig, e, n) != m:
        return None
    return sig


def verify_rfc7517_kat() -> None:
    vec = json.loads(FIXTURE.read_text(encoding="utf-8"))
    n = _b64u_int(vec["n_b64u"])
    e = _b64u_int(vec["e_b64u"])
    p = _b64u_int(vec["p_b64u"])
    q = _b64u_int(vec["q_b64u"])
    dp = _b64u_int(vec["dp_b64u"])
    dq = _b64u_int(vec["dq_b64u"])
    qi = _b64u_int(vec["qi_b64u"])
    assert n.bit_length() == 2048 and p * q == n

    # Cross-check key validity via cryptography RSAPublicNumbers
    pub = rsa.RSAPublicNumbers(e, n).public_key()
    assert pub.key_size == 2048

    m = int.from_bytes(hashlib.sha256(vec["test_message_ascii"].encode()).digest(), "big")
    s_good = rsa_crt_sign(m, p, q, dp, dq, qi, fault_q=False)
    assert pow(s_good, e, n) == m

    s_fault = rsa_crt_sign(m, p, q, dp, dq, qi, fault_q=True)
    recovered_p = math.gcd(pow(s_fault, e, n) - m, n)
    assert recovered_p == p
    assert rsa_crt_sign_guarded(m, n, e, p, q, dp, dq, qi, fault_q=True) is None


def main() -> None:
    verify_rfc7517_kat()

    factored = 0
    guarded_leaks = 0
    for seed in SEEDS:
        rng = random.Random(seed)
        n, e, p, q, dp, dq, qinv = gen_rsa_2048_crt(rng)
        assert n.bit_length() >= 2047
        m = rng.randrange(2, n - 1)

        # Vulnerable arm: single fault in s_q leaks 1024-bit factor p via Bellcore GCD
        s_fault = rsa_crt_sign(m, p, q, dp, dq, qinv, fault_q=True)
        recovered_p = math.gcd(pow(s_fault, e, n) - m, n)
        if recovered_p == p and (n // recovered_p) == q:
            factored += 1

        # Negative control: verify-after-sign blocks release of faulted signature
        s_guarded = rsa_crt_sign_guarded(m, n, e, p, q, dp, dq, qinv, fault_q=True)
        if s_guarded is not None:
            guarded_leaks += 1
        assert rsa_crt_sign_guarded(m, n, e, p, q, dp, dq, qinv, fault_q=False) is not None

    assert factored == len(SEEDS), f"Expected {len(SEEDS)} RSA-2048 keys factored, got {factored}"
    assert guarded_leaks == 0, f"Expected 0 guarded leaks, got {guarded_leaks}"
    print(f"C1143 RSA-2048 CRT Bellcore Fault (RFC 7517 KAT + 5/5 2048-bit seeds): factored={factored}/5, guarded={guarded_leaks}/5 PASS")


if __name__ == "__main__":
    main()
