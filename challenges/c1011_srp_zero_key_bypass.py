#!/usr/bin/env python3
"""
C1011: SRP-6a Zero-Client-Key (A = 0 mod N) Login Bypass (Cryptopals #37)
========================================================================
In SRP-6a, the server computes `S = (A * v^u)^b mod N` and derives
`K = SHA-256(S)`.
- If the server fails to check `A % N != 0`, an attacker sends `A = 0` (or
  `A = k * N`), forcing `S = 0` regardless of the victim's password verifier `v`.
  The attacker computes `HMAC(SHA-256(0), salt)` and logs in without knowing
  the password (`20/20` bypassed).
- Control: RFC 5054 validation (`A % N != 0`) rejects `20/20` malicious logins
  (`0/20` bypassed).

Primitive : srp zero key bypass
Technique : C1011: SRP-6a Zero-Client-Key (A = 0 mod N) Login Bypass (Cryptopals #37)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1011_srp_zero_key_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import os
import secrets

# 256-bit safe prime for fast SRP-6a demo
N = int(
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD1"
    "29024E088A67CC74020BBEA63B139B22514A08798E3404DD"
    "EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245"
    "E485B576625E7EC6F44C42E9A63A3620FFFFFFFFFFFFFFFF",
    16,
)
G = 2


def srp_server_verify(A: int, v: int, b: int, u: int, salt: bytes, proof: bytes, validate_a: bool) -> bool:
    if validate_a and (A % N) == 0:
        return False
    S = pow((A * pow(v, u, N)) % N, b, N)
    K = hashlib.sha256(S.to_bytes((S.bit_length() + 7) // 8 or 1, "big")).digest()
    expected = hmac.new(K, salt, hashlib.sha256).digest()
    return hmac.compare_digest(expected, proof)


def main():
    trials = 20
    bypassed = 0
    validated_ctrl = 0

    zero_key = hashlib.sha256(b"\x00").digest()
    for i in range(trials):
        salt = os.urandom(16)
        x = int.from_bytes(hashlib.sha256(salt + b"super-secret-password").digest(), "big")
        v = pow(G, x, N)
        b = secrets.randbelow(N - 2) + 2
        u = secrets.randbelow(N - 2) + 2

        # Attacker sends A = 0 or A = (i + 1) * N without knowing password
        A_mal = 0 if (i % 2 == 0) else (i + 1) * N
        forged_proof = hmac.new(zero_key, salt, hashlib.sha256).digest()

        if srp_server_verify(A_mal, v, b, u, salt, forged_proof, validate_a=False):
            bypassed += 1
        if srp_server_verify(A_mal, v, b, u, salt, forged_proof, validate_a=True):
            validated_ctrl += 1

    print(
        f"c1011_srp_zero_key_bypass: unvalidated_bypassed={bypassed}/{trials}, "
        f"rfc5054_ctrl={validated_ctrl}/{trials}"
    )
    assert bypassed == trials
    assert validated_ctrl == 0
    return {"bypassed": bypassed, "validated_ctrl": validated_ctrl}


if __name__ == "__main__":
    main()
