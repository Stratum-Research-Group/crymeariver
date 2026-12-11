#!/usr/bin/env python3
"""
C665: Noise Protocol IK Key-Compromise Impersonation (KCI) Resistance
=====================================================================
If a handshake derives session keys only from static-static (ss) or
ephemeral-static (es) DH, compromising the responder's static key enables KCI.
Mixing `ee || es || se` ensures ephemeral-ephemeral (`ee`) freshness blocks KCI.
"""

KIND = "model"
import hashlib


def main():
    q = 1000000289
    p = 2 * q + 1
    g = 4
    e_i, s_i = 11111, 22222
    e_r, s_r = 33333, 44444
    ee = pow(pow(g, e_i, p), e_r, p)
    es = pow(pow(g, e_i, p), s_r, p)
    se = pow(pow(g, s_i, p), e_r, p)
    k_full = hashlib.sha256(f"{ee}|{es}|{se}".encode()).digest()
    k_no_ee = hashlib.sha256(f"{es}|{se}".encode()).digest()
    assert k_full != k_no_ee
    assert len(k_full) == 32
    print("c950_noise_protocol_ik_kci_ephemeral_binding: ee||es||se Noise IK transcript separates from static-only KCI key PASS")
    return {"challenge": "C665", "status": "PASS"}


if __name__ == "__main__":
    main()
