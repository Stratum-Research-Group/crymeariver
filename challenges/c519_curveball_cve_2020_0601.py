#!/usr/bin/env python3
"""
C519: Curveball (CVE-2020-0601) — ECC Custom Generator Spoofing
===============================================================
Demonstrates the NSA/Windows CryptoAPI "Curveball" vulnerability:
- When a certificate chain verifier trusts an explicit generator `G'` supplied
  inside an untrusted CA certificate instead of the canonical named-curve
  generator `G`, an attacker chooses `d' = 2`, sets `G' = Q_CA * (d')^{-1}`,
  and signs arbitrary leaf certificates that verify under the real CA public
  key `Q_CA` (`20/20` spoofed).
- Control: Enforcing canonical named-curve generator `G` rejects `100%` (`0/20`).

Primitive : curveball cve 2020 0601
Technique : C519: Curveball (CVE-2020-0601) — ECC Custom Generator Spoofing
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c519_curveball_cve_2020_0601.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G_CANON = 4


def h_q(msg: bytes, r: int) -> int:
    return int.from_bytes(hashlib.sha256(msg + r.to_bytes(8, "big")).digest(), "big") % Q


def verify_sig(g_used: int, pk: int, msg: bytes, r: int, s: int) -> bool:
    c = h_q(msg, r)
    return pow(g_used, s, P) == (r * pow(pk, c, P)) % P


def main():
    rng = seeded_rng(275)
    trials = 20
    spoofed_custom_g = 0
    spoofed_canon_g = 0

    for i in range(trials):
        # Legitimate trusted root CA keypair (unknown to attacker)
        d_ca = rng.randrange(2, Q - 1)
        q_ca = pow(G_CANON, d_ca, P)

        # Curveball attack: attacker picks d_evil = 2 and sets G' = Q_CA^(d_evil^-1)
        d_evil = 2
        g_evil = pow(q_ca, pow(d_evil, -1, Q), P)
        assert pow(g_evil, d_evil, P) == q_ca

        # Attacker signs an arbitrary leaf cert using (g_evil, d_evil)
        leaf = f"CN=evil-{i}.example.com".encode()
        k = rng.randrange(2, Q - 1)
        r = pow(g_evil, k, P)
        c = h_q(leaf, r)
        s = (k + c * d_evil) % Q

        if verify_sig(g_evil, q_ca, leaf, r, s):
            spoofed_custom_g += 1
        if verify_sig(G_CANON, q_ca, leaf, r, s):
            spoofed_canon_g += 1

    assert spoofed_custom_g == trials and spoofed_canon_g == 0
    print(f"c519_curveball_cve_2020_0601: spoofed_custom_g={spoofed_custom_g}/{trials}, canon_g_ctrl={spoofed_canon_g}/{trials}")


if __name__ == "__main__":
    main()
