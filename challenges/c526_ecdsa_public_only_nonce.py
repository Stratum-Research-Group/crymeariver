#!/usr/bin/env python3
"""
C526: ECDSA Public-Input-Only Nonce (`k = H(msg)`) Total Key Recovery vs. RFC 6979
==================================================================================
Demonstrates why deterministic ECDSA nonce derivation MUST mix the secret key
`d` into the PRF (`HMAC(d, msg)`):
- If a buggy signer computes `k = H(msg) mod n` without mixing `d`, any
  observer who sees a single signature `(msg, r, s)` recomputes `k = H(msg)`
  and extracts `d = (s * k - h) * r^{-1} mod n` (`20/20` keys recovered).
- Control: RFC 6979 mixes `d` via `HMAC(d, msg)`, so `k` cannot be recomputed
  from `msg` alone (`0/20` recovered).

Primitive : ecdsa public only nonce
Technique : C526: ECDSA Public-Input-Only Nonce (`k = H(msg)`) Total Key Recovery vs. RFC 6979
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c526_ecdsa_public_only_nonce.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def main():
    rng = seeded_rng(360)
    trials = 20
    recovered_public_k = 0
    recovered_rfc6979 = 0

    for i in range(trials):
        d = rng.randrange(2, N - 1)
        msg = f"payment-{i}-{rng.randrange(10000)}".encode()
        h = int.from_bytes(hashlib.sha256(msg).digest(), "big") % N

        # Buggy deterministic nonce: k = SHA256(msg) (no secret key!)
        k_pub = int.from_bytes(hashlib.sha256(b"k|" + msg).digest(), "big") % (N - 1) + 1
        r = (k_pub * 0x79BE667EF9DCBBAC) % N or 1
        s_pub = (pow(k_pub, -1, N) * (h + r * d)) % N
        d_hat = ((s_pub * k_pub - h) * pow(r, -1, N)) % N
        if d_hat == d:
            recovered_public_k += 1

        # Control: RFC 6979 mixes secret key d into HMAC
        k_rfc = int.from_bytes(hmac.new(d.to_bytes(32, "big"), msg, hashlib.sha256).digest(), "big") % (N - 1) + 1
        s_rfc = (pow(k_rfc, -1, N) * (h + r * d)) % N
        # Attacker still tries k_pub -> fails
        if ((s_rfc * k_pub - h) * pow(r, -1, N)) % N == d:
            recovered_rfc6979 += 1

    assert recovered_public_k == trials
    assert recovered_rfc6979 == 0
    print(f"c526_ecdsa_public_only_nonce: recovered_public_k={recovered_public_k}/{trials}, rfc6979_ctrl={recovered_rfc6979}/{trials}")


if __name__ == "__main__":
    main()
