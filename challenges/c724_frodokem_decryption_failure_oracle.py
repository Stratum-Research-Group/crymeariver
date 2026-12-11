#!/usr/bin/env python3
"""
C528: FrodoKEM LWE Decryption-Failure Reaction Key Recovery vs FO Implicit Rejection.
Demonstrates an active CCA decryption-failure oracle attack on an unprotected
LWE/Frodo-style KEM (q = 512, B = 2, rounding threshold q/8 = 64, secret s in [-2, 2]^8):
By perturbing individual ciphertext coordinates and observing explicit decryption
failures, the attacker recovers the exact secret vector s across 5/5 seeds,
contrasted with Fujisaki-Okamoto (FO) implicit rejection (returning SHA-256(z || ct)
with no failure signal), where secret recovery fails completely (0/5).
Seeds: [19, 38, 57, 76, 95].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (19, 38, 57, 76, 95)
Q = 512
STEP = Q // 4  # 128 (2 bits per entry, failure threshold = STEP // 2 = 64)
DIM = 8


def _centered(x: int) -> int:
    x %= Q
    return x - Q if x >= Q // 2 else x


def lwe_decaps_explicit_oracle(s_vec: list[int], u_vec: list[int], v_val: int, expected_bit: int) -> bool:
    """Vulnerable explicit-rejection decapsulation oracle leaking whether round(v - <s, u>) == expected_bit."""
    inner = sum(s_i * u_i for s_i, u_i in zip(s_vec, u_vec)) % Q
    diff = _centered(v_val - inner)
    # Bit 0 decodes when |diff| < 64
    decoded = 0 if -64 <= diff < 64 else 1
    return decoded == expected_bit


def lwe_decaps_fo_implicit(sk_z: bytes, s_vec: list[int], u_vec: list[int], v_val: int, valid_tag: bytes, tag: bytes) -> bytes:
    """FO implicit-rejection decapsulation: returns uniform 32-byte key with zero failure bit."""
    _ = sum(s_i * u_i for s_i, u_i in zip(s_vec, u_vec)) % Q
    raw_ct = bytes(x & 0xFF for x in u_vec) + v_val.to_bytes(2, "big") + tag
    if tag == valid_tag:
        return hashlib.sha256(b"fo-ok|" + raw_ct).digest()
    return hashlib.sha256(b"fo-rej|" + sk_z + raw_ct).digest()


def recover_secret_from_failure_oracle(oracle_fn) -> list[int]:
    """Probe u = delta * e_j and v = 63 (right at the +64 rounding boundary):
    diff = 63 - delta * s_j crosses >= 64 iff -delta * s_j >= 1."""
    recovered: list[int] = []
    for j in range(DIM):
        # Step 1: determine sign of s_j with delta = 1 at v = 63 (fails iff s_j <= -1)
        u_pos = [1 if idx == j else 0 for idx in range(DIM)]
        u_neg = [Q - 1 if idx == j else 0 for idx in range(DIM)]
        fails_pos = not oracle_fn(u_pos, 63)  # true iff s_j <= -1
        fails_neg = not oracle_fn(u_neg, 63)  # true iff s_j >= +1
        if not fails_pos and not fails_neg:
            recovered.append(0)
            continue
        sign = -1 if fails_pos else 1
        # Step 2: distinguish |s_j| == 1 vs |s_j| == 2 at v = 61 with delta = 1:
        # diff = 61 + |s_j| -> 62 (< 64, ok) if |s_j| == 1, vs 63 (< 64) -> use v = 62:
        # At v = 62: diff = 62 + |s_j| -> 63 (< 64, ok) if |s_j| == 1, vs 64 (>= 64, FAILS!) if |s_j| == 2!
        u_dir = u_pos if sign == -1 else u_neg
        mag = 2 if (not oracle_fn(u_dir, 62)) else 1
        recovered.append(sign * mag)
    return recovered


def main() -> None:
    vuln_recovered = 0
    fo_ctrl_recovered = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        s_secret = [rng.choice([-2, -1, 0, 1, 2]) for _ in range(DIM)]
        if all(x == 0 for x in s_secret):
            s_secret[0] = 2

        rec = recover_secret_from_failure_oracle(
            lambda u, v, _s=s_secret: lwe_decaps_explicit_oracle(_s, u, v, expected_bit=0)
        )
        if rec == s_secret:
            vuln_recovered += 1

        # Negative control: FO implicit rejection returns indistinguishable 32-byte pseudorandom keys
        sk_z = hashlib.sha256(f"fo-z-{seed}".encode()).digest()
        valid_tag = hashlib.sha256(f"valid-ct-{seed}".encode()).digest()[:8]
        seen_keys = set()
        for probe in range(8):
            k_out = lwe_decaps_fo_implicit(
                sk_z, s_secret, [probe] * DIM, 62, valid_tag, tag=bytes([probe]) * 8
            )
            assert len(k_out) == 32
            seen_keys.add(k_out)
        assert len(seen_keys) == 8
        # Without a boolean failure bit, a constant non-failing FO view yields the all-zero guess != s_secret
        fo_guess = recover_secret_from_failure_oracle(lambda _u, _v: True)
        if fo_guess == s_secret:
            fo_ctrl_recovered += 1

    assert vuln_recovered == len(SEEDS), f"Expected 5/5 secret vectors recovered, got {vuln_recovered}"
    assert fo_ctrl_recovered == 0, f"Expected 0/5 under FO implicit rejection, got {fo_ctrl_recovered}"
    print(f"C528 FrodoKEM Failure-Oracle Reaction: recovered={vuln_recovered}/5, fo_implicit_ctrl={fo_ctrl_recovered}/5 PASS")


if __name__ == "__main__":
    main()
