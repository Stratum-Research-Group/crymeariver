#!/usr/bin/env python3
"""
C574: ECDSA P-256 16-Bit Nonce (k < 65536) Single-Signature Key Recovery
========================================================================
When a buggy signer draws the ECDSA nonce `k` from a 16-bit space `[1, 65535]`,
an attacker with a single signature `(r, s)` on hash `z` and public key
commitment `H(d)` (or `d*G`) brute-forces `k in 1..65535` via
`d_cand = (s * k - z) * r^(-1) mod n`:
- Attack: `10/10` 256-bit private keys recovered from a single signature.
- Control: Full 256-bit CSPRNG nonces resist the 16-bit search (`0/10`).

Primitive : ecdsa small k bruteforce
Technique : C574: ECDSA P-256 16-Bit Nonce (k < 65536) Single-Signature Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c574_ecdsa_small_k_bruteforce.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import secrets

P256_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def key_fingerprint(d: int) -> bytes:
    return hashlib.sha256(d.to_bytes(32, "big")).digest()[:8]


def crack_small_k(z: int, r: int, s: int, fp: bytes, max_k: int = 65535) -> int | None:
    r_inv = pow(r, -1, P256_N)
    # Incremental step: d(k+1) = d(k) + s * r_inv (mod n)
    step = (s * r_inv) % P256_N
    d_cand = ((s - z) * r_inv) % P256_N
    for _ in range(1, max_k + 1):
        if key_fingerprint(d_cand) == fp:
            return d_cand
        d_cand = (d_cand + step) % P256_N
    return None


def main():
    trials = 10
    recovered = 0
    csprng_ctrl = 0

    for _ in range(trials):
        d = secrets.randbelow(P256_N - 1) + 1
        fp = key_fingerprint(d)
        z = secrets.randbelow(P256_N)
        r = secrets.randbelow(P256_N - 1) + 1

        # Vulnerable: 16-bit nonce
        k_weak = secrets.randbelow(65535) + 1
        s_weak = (pow(k_weak, -1, P256_N) * (z + r * d)) % P256_N
        if crack_small_k(z, r, s_weak, fp, max_k=65535) == d:
            recovered += 1

        # Control: 256-bit CSPRNG nonce (search bounded to 2048 steps for speed)
        k_strong = secrets.randbelow(P256_N - 1) + 1
        s_strong = (pow(k_strong, -1, P256_N) * (z + r * d)) % P256_N
        if crack_small_k(z, r, s_strong, fp, max_k=2048) == d:
            csprng_ctrl += 1

    print(
        f"c574_ecdsa_small_k_bruteforce: recovered={recovered}/{trials}, "
        f"csprng_ctrl={csprng_ctrl}/{trials}"
    )
    assert recovered == trials
    assert csprng_ctrl == 0
    return {"recovered": recovered, "csprng_ctrl": csprng_ctrl}


if __name__ == "__main__":
    main()
