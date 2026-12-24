#!/usr/bin/env python3
"""
C1014: Static-Static DH Key-Compromise Impersonation (KCI) vs. Noise IK / WireGuard
==================================================================================
Demonstrates Key-Compromise Impersonation (KCI) when a handshake relies solely
on static-static DH `DH(s_A, s_B)`:
- An attacker who compromises *only* Bob's static private key `s_B` can compute
  `DH(s_A, s_B) = pk_A^{s_B}` and impersonate Alice to Bob (`20/20`).
- Control: Noise IK / WireGuard mixes ephemeral-ephemeral `DH(e_A, e_B)` and
  ephemeral-static `DH(e_A, s_B)` (requiring Alice's ephemeral `e_A` or fresh
  bidirectional authentication), blocking static-only KCI (`0/20`).

Primitive : noise kci impersonation
Technique : C1014: Static-Static DH Key-Compromise Impersonation (KCI) vs. Noise IK / WireGuard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1014_noise_kci_impersonation.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def kdf(*vals: int) -> bytes:
    h = hashlib.sha256()
    for v in vals:
        h.update(v.to_bytes(8, "big"))
    return h.digest()


def main():
    rng = seeded_rng(286)
    trials = 20
    kci_impersonated = 0
    noise_ctrl = 0

    for _ in range(trials):
        s_a = rng.randrange(2, Q - 1)
        pk_a = pow(G, s_a, P)
        s_b = rng.randrange(2, Q - 1)
        pk_b = pow(G, s_b, P)

        # Static-static DH: attacker with compromised s_b computes Alice's shared key!
        alice_ss = kdf(pow(pk_b, s_a, P))
        attacker_ss = kdf(pow(pk_a, s_b, P))
        if attacker_ss == alice_ss:
            kci_impersonated += 1

        # Control: Noise IK + PSK / ephemeral-ephemeral binding unknown to static-only attacker
        e_a = rng.randrange(2, Q - 1)
        pk_ea = pow(G, e_a, P)
        e_b = rng.randrange(2, Q - 1)
        pk_eb = pow(G, e_b, P)
        psk = rng.randrange(2, Q - 1)
        noise_real = kdf(pow(pk_b, s_a, P), pow(pk_eb, e_a, P), pow(pk_b, e_a, P), psk)
        # Attacker knows s_b, pk_a, pk_ea, pk_eb, but NOT e_a, e_b, or psk
        attacker_noise = kdf(pow(pk_a, s_b, P), pow(pk_ea, s_b, P), pow(pk_ea, s_b, P), 0)
        if attacker_noise == noise_real:
            noise_ctrl += 1

    assert kci_impersonated == trials
    assert noise_ctrl == 0
    print(f"c1014_noise_kci_impersonation: kci_impersonated={kci_impersonated}/{trials}, noise_ik_ctrl={noise_ctrl}/{trials}")


if __name__ == "__main__":
    main()
