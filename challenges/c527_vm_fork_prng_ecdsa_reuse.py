#!/usr/bin/env python3
"""
C527: Forked-VM PRNG State Reuse — Cross-Process ECDSA Nonce Collision
======================================================================
Demonstrates why userspace PRNGs MUST re-seed on `fork()` / VM snapshot clone:
- Two cloned VM instances sharing the same PRNG seed generate identical ECDSA
  nonces `k_1 == k_2` when signing different messages `m_1 != m_2`, leaking
  the private key `d` immediately (`20/20` keys recovered).
- Control: Kernel `getrandom()` / VM-generation-ID re-seeding produces
  independent nonces `k_1 != k_2` across clones (`0/20`).

Primitive : vm fork prng ecdsa reuse
Technique : C527: Forked-VM PRNG State Reuse — Cross-Process ECDSA Nonce Collision
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c527_vm_fork_prng_ecdsa_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def main():
    rng = seeded_rng(365)
    trials = 20
    recovered_cloned = 0
    recovered_reseeded = 0

    for i in range(trials):
        d = rng.randrange(2, N - 1)
        vm_seed = rng.getrandbits(64)
        h1 = int.from_bytes(hashlib.sha256(f"vm-a-{i}".encode()).digest(), "big") % N
        h2 = int.from_bytes(hashlib.sha256(f"vm-b-{i}".encode()).digest(), "big") % N

        # Cloned VMs share identical PRNG state -> k1 == k2!
        k1 = random.Random(vm_seed).randrange(1, N)
        k2 = random.Random(vm_seed).randrange(1, N)
        r = (k1 * 0x79BE667EF9DCBBAC) % N or 1
        s1 = (pow(k1, -1, N) * (h1 + r * d)) % N
        s2 = (pow(k2, -1, N) * (h2 + r * d)) % N
        k_hat = ((h1 - h2) * pow((s1 - s2) % N, -1, N)) % N
        if ((s1 * k_hat - h1) * pow(r, -1, N)) % N == d:
            recovered_cloned += 1

        # Control: VM-generation-ID re-seeding gives independent k2_re != k1
        k2_re = random.Random(vm_seed ^ rng.getrandbits(64)).randrange(1, N)
        s2_re = (pow(k2_re, -1, N) * (h2 + r * d)) % N
        k_hat_re = ((h1 - h2) * pow((s1 - s2_re) % N, -1, N)) % N
        if ((s1 * k_hat_re - h1) * pow(r, -1, N)) % N == d:
            recovered_reseeded += 1

    assert recovered_cloned == trials
    assert recovered_reseeded == 0
    print(f"c527_vm_fork_prng_ecdsa_reuse: recovered_cloned={recovered_cloned}/{trials}, reseeded_ctrl={recovered_reseeded}/{trials}")


if __name__ == "__main__":
    main()
