#!/usr/bin/env python3
"""
C1125: RSA-CRT Fault Attack with Unknown Message (s vs. Faulty s')
=================================================================
Demonstrates factoring an RSA modulus `N = p * q` via a CRT fault WITHOUT
knowing the signed message `m`:
- If a signer outputs a clean CRT signature `s` and a faulty CRT signature `s'`
  (where `s_q` was glitched while `s_p` stayed intact) on an *unknown* message
  `m`, then `s - s' ≡ 0 (mod p)` and `s - s' != 0 (mod q)`, so `gcd(s - s', N) = p`
  factors `N` immediately (`10/10` factored).
- Control: Verify-before-release (`s^e == m mod N`) detects and suppresses the
  faulty signature `s'` before output (`0/10` factored).

Primitive : rsa crt fault unknown msg
Technique : C1125: RSA-CRT Fault Attack with Unknown Message (s vs. Faulty s')
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1125_rsa_crt_fault_unknown_msg.py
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
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def crt_sign(m: int, p: int, q: int, dp: int, dq: int, qinv: int, fault_q: bool = False) -> int:
    sp = pow(m, dp, p)
    sq = pow(m, dq, q)
    if fault_q:
        sq ^= 1
    h = (qinv * (sp - sq)) % p
    return sq + h * q


def main():
    rng = seeded_rng(309)
    trials = 10
    factored = 0
    verified_ctrl = 0

    for _ in range(trials):
        while True:
            p, q = gen_prime(rng, 32), gen_prime(rng, 32)
            if p != q and math.gcd(65537, (p - 1) * (q - 1)) == 1:
                break
        n = p * q
        e = 65537
        dp = pow(e, -1, p - 1)
        dq = pow(e, -1, q - 1)
        qinv = pow(q, -1, p)
        m_unknown = rng.randrange(2, n - 1)

        s_clean = crt_sign(m_unknown, p, q, dp, dq, qinv, fault_q=False)
        s_fault = crt_sign(m_unknown, p, q, dp, dq, qinv, fault_q=True)

        # Attacker never sees m_unknown; only (s_clean, s_fault, n)
        g = math.gcd((s_clean - s_fault) % n, n)
        if 1 < g < n and n % g == 0:
            factored += 1

        # Control: verify-before-release suppresses s_fault because s_fault^e != m (mod n)
        released = s_fault if pow(s_fault, e, n) == m_unknown else None
        if released is not None:
            verified_ctrl += 1

    assert factored == trials
    assert verified_ctrl == 0
    print(f"c1125_rsa_crt_fault_unknown_msg: factored={factored}/{trials}, verify_before_release_ctrl={verified_ctrl}/{trials}")


if __name__ == "__main__":
    main()
