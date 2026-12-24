#!/usr/bin/env python3
"""
C1142: RFC 6979 Deterministic Nonce Glitch Fault Injection vs. Hedged Signing
==========================================================================
Demonstrates fault-injection key recovery against pure deterministic ECDSA
(RFC 6979 without hedging):
- Signing the same message twice produces the same deterministic nonce `k`.
  If a transient fault flips a byte in the message hash `h -> h'` on the
  second execution while `k` is unchanged, `d = (s1 - s2)^{-1}(h1 - h2) mod n`
  recovers the private key immediately (`20/20`).
- Control: Hedged RFC 6979 (mixing fresh auxiliary entropy into nonce derivation)
  produces independent `k1 != k2` even under identical input + fault (`0/20`).

Primitive : rfc6979 glitch fault
Technique : C1142: RFC 6979 Deterministic Nonce Glitch Fault Injection vs. Hedged Signing
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1142_rfc6979_glitch_fault.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def derive_k(sk_bytes: bytes, msg: bytes, aux: bytes = b"") -> int:
    return int.from_bytes(hmac.new(sk_bytes, msg + aux, hashlib.sha256).digest(), "big") % (N - 1) + 1


def main():
    rng = seeded_rng(262)
    trials = 20
    recovered = 0
    hedged_ctrl = 0

    for i in range(trials):
        d = rng.randrange(2, N - 1)
        sk_bytes = d.to_bytes(32, "big")
        msg = f"tx-payload-{i}".encode()
        h1 = int.from_bytes(hashlib.sha256(msg).digest(), "big") % N
        h2 = (h1 ^ 0x01) % N  # Single-bit transient fault in hash register

        # Pure deterministic RFC 6979: same k on both executions
        k = derive_k(sk_bytes, msg)
        r = (k * 0x79BE667EF9DCBBAC) % N or 1
        s1 = (pow(k, -1, N) * (h1 + r * d)) % N
        s2 = (pow(k, -1, N) * (h2 + r * d)) % N
        k_hat = ((h1 - h2) * pow((s1 - s2) % N, -1, N)) % N
        d_hat = ((s1 * k_hat - h1) * pow(r, -1, N)) % N
        if d_hat == d:
            recovered += 1

        # Control: hedged signing mixes fresh auxiliary entropy
        k_a = derive_k(sk_bytes, msg, rng.randbytes(32))
        k_b = derive_k(sk_bytes, msg, rng.randbytes(32))
        s1_h = (pow(k_a, -1, N) * (h1 + r * d)) % N
        s2_h = (pow(k_b, -1, N) * (h2 + r * d)) % N
        k_hat_h = ((h1 - h2) * pow((s1_h - s2_h) % N, -1, N)) % N
        d_hat_h = ((s1_h * k_hat_h - h1) * pow(r, -1, N)) % N
        if d_hat_h == d:
            hedged_ctrl += 1

    assert recovered == trials
    assert hedged_ctrl == 0
    print(f"c1142_rfc6979_glitch_fault: recovered={recovered}/{trials}, hedged_ctrl={hedged_ctrl}/{trials}")


if __name__ == "__main__":
    main()
