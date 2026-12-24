#!/usr/bin/env python3
"""
C404: RSA-CRT dp/dq Fault-Injection Key Recovery
================================================
Demonstrates how a single-bit fault in the CRT exponent dq (or dp) during
RSA-CRT signing produces a faulty signature s' such that gcd(s - s', N)
immediately factors N:
- Attack: `20/20` 1024-bit RSA moduli factored from a single faulty CRT sig.
- Control: `0/20` factored when the signer verifies pow(s', e, N) == m before
  releasing the signature.

Primitive : rsa crt dp dq mismatch
Technique : C404: RSA-CRT dp/dq Fault-Injection Key Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c404_rsa_crt_dp_dq_mismatch.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import math
import os
from cryptography.hazmat.primitives.asymmetric import rsa


def crt_sign(m: int, p: int, q: int, dp: int, dq: int, qinv: int) -> int:
    sp = pow(m, dp, p)
    sq = pow(m, dq, q)
    h = (qinv * (sp - sq)) % p
    return sq + h * q


def main():
    trials = 20
    factored = 0
    guarded_ctrl = 0

    for _ in range(trials):
        priv = rsa.generate_private_key(public_exponent=65537, key_size=1024)
        pn = priv.private_numbers()
        p, q = pn.p, pn.q
        n = p * q
        e = 65537
        dp, dq = pn.dmp1, pn.dmq1
        qinv = pn.iqmp

        m = int.from_bytes(os.urandom(64), "big") % n
        s_valid = crt_sign(m, p, q, dp, dq, qinv)
        # Inject single-bit fault in dq
        s_fault = crt_sign(m, p, q, dp, dq ^ 1, qinv)

        g = math.gcd(s_valid - s_fault, n)
        if 1 < g < n and n % g == 0:
            factored += 1

        # Control: verify-before-release blocks faulty signature output
        released = s_fault if pow(s_fault, e, n) == m else None
        if released is not None:
            gc = math.gcd(s_valid - released, n)
            if 1 < gc < n:
                guarded_ctrl += 1

    print(f"c404_rsa_crt_dp_dq_mismatch: factored={factored}/{trials} (1024-bit), guarded_ctrl={guarded_ctrl}/{trials}")
    assert factored == trials
    assert guarded_ctrl == 0
    return {"factored": factored, "guarded_ctrl": guarded_ctrl}


if __name__ == "__main__":
    main()
