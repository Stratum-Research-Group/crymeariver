#!/usr/bin/env python3
"""
C1130: Ed25519 Deterministic-Nonce Fault Attack (Romailler-Pelissier)
====================================================================
Ed25519 computes deterministic nonce r = H(prefix || M), R = r*B,
h = H(R || A || M), and S = r + h * a mod L. If a single glitch faults the
message/hash input during h (producing h' != h) while reusing the same r,
then S - S' = (h - h') * a mod L, immediately recovering the private scalar
a = (S - S') * (h - h')^{-1} mod L!
Fix: verify-after-sign (check S*B == R + h*A before releasing signature).

Primitive : hw ed25519 deterministic nonce fault recovery
Technique : C1130: Ed25519 Deterministic-Nonce Fault Attack (Romailler-Pelissier)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1130_hw_ed25519_deterministic_nonce_fault_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def h_mod(data: bytes, order: int) -> int:
    return int.from_bytes(hashlib.sha256(data).digest(), "big") % order


def main():
    L = 1000000289
    p = 2 * L + 1
    B = 4
    a_secret = 77712345
    A_pub = pow(B, a_secret, p)

    msg = b"firmware-release-v11.0.0"
    r = h_mod(b"ed25519-prefix|" + msg, L)
    R = pow(B, r, p)

    # Normal signature
    h_good = h_mod(f"{R}|{A_pub}|{msg.decode()}".encode(), L)
    S_good = (r + h_good * a_secret) % L

    # Faulted signature: glitch flips 1 bit in h while r is identical!
    h_fault = h_good ^ 1
    S_fault = (r + h_fault * a_secret) % L

    # Attacker recovers exact private scalar a from (S_good, S_fault)
    recovered_a = ((S_good - S_fault) * pow((h_good - h_fault) % L, -1, L)) % L
    assert recovered_a == a_secret

    # Fix: verify-after-sign catches faulted signature before release
    assert pow(B, S_good, p) == (R * pow(A_pub, h_good, p)) % p
    assert pow(B, S_fault, p) != (R * pow(A_pub, h_good, p)) % p

    print(
        f"c1130_hw_ed25519_deterministic_nonce_fault_recovery: single fault on h recovered exact "
        f"Ed25519 scalar a={recovered_a}; verify-after-sign blocks PASS"
    )
    return {"challenge": "C824", "recovered_a": recovered_a, "status": "PASS"}


if __name__ == "__main__":
    main()
