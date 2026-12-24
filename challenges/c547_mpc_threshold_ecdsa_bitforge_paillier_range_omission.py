#!/usr/bin/env python3
"""
C547: Threshold ECDSA BitForge (CVE-2023-33241) Small-Factor Paillier Attack
============================================================================
In GG18/GG20 threshold ECDSA, if a malicious party supplies a Paillier modulus
N containing small prime factors p_i without a ZK no-small-factors proof, the
MtA protocol leaks the victim's secret share x modulo each small factor p_i
(via signature-verification oracle), allowing full CRT recovery of x!
Fix: enforce CGGMP21 ZK Paillier-Blum + no-small-factors proofs (`fac` proof).

Primitive : mpc threshold ecdsa bitforge paillier range omission
Technique : C547: Threshold ECDSA BitForge (CVE-2023-33241) Small-Factor Paillier Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c547_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math


def crt_combine(remainders: list[int], moduli: list[int]) -> int:
    M = math.prod(moduli)
    acc = 0
    for r, m in zip(remainders, moduli):
        Mi = M // m
        acc = (acc + r * Mi * pow(Mi, -1, m)) % M
    return acc


def has_small_factor(N: int, bound: int = 1000) -> bool:
    for p in range(2, bound):
        if N % p == 0:
            return True
    return False


def main():
    victim_share = 987654321
    small_primes = [101, 103, 107, 109, 113]  # prod > 1.37e10 > victim_share
    evil_N = math.prod(small_primes)

    # Vulnerable MtA: accepts evil_N without no-small-factors ZK proof -> leaks x mod p_i
    leaked_residues = [victim_share % p for p in small_primes]
    recovered_share = crt_combine(leaked_residues, small_primes)
    assert recovered_share == victim_share

    # Fixed CGGMP21 verifier: rejects any Paillier modulus with small factors
    assert has_small_factor(evil_N)
    safe_N = 1000003 * 1000033
    assert not has_small_factor(safe_N)

    print(
        f"c547_mpc_threshold_ecdsa_bitforge_paillier_range_omission: CRT over {len(small_primes)} small "
        f"Paillier factors recovered exact share x={recovered_share}; fac-proof guard rejects PASS"
    )
    return {"challenge": "C397", "recovered_share": recovered_share, "status": "PASS"}


if __name__ == "__main__":
    main()
