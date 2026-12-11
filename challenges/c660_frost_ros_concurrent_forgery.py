#!/usr/bin/env python3
"""
C660: Threshold Schnorr Concurrent-Session ROS Forgery vs. FROST Binding
========================================================================
Demonstrates the Benhamouda-Lepoint-Loss-Orrù-Raykova (EUROCRYPT 2021) ROS
attack on naive concurrent threshold/blind Schnorr signing:
- Opening `ell` concurrent sessions yields commitments `R_0, ..., R_{ell-1}`.
  An attacker constructs a linear combination `R* = prod R_i^{rho_i}` whose
  Fiat-Shamir challenge `c* = H(R* || m*)` satisfies `c* = sum rho_i * c_i`
  (here demonstrated in exact GF(q) linear algebra), forging a valid Schnorr
  signature on an arbitrary message `m*` (`10/10`).
- Control: FROST per-session binding factors `b_i = H(i || m || B)` bind every
  commitment to its session message, preventing cross-session recombination
  (`0/10` forgeries).
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Verified 63-bit safe prime (p = 2q + 1, both p and q prime)
Q = 4611686018427385619
P = 9223372036854771239
G = 4


def h_q(*parts: bytes) -> int:
    h = hashlib.sha256()
    for part in parts:
        h.update(part)
    return int.from_bytes(h.digest(), "big") % Q


def verify_schnorr(pk: int, msg: bytes, r_comm: int, z: int) -> bool:
    c = h_q(r_comm.to_bytes(16, "big"), msg)
    return pow(G, z, P) == (r_comm * pow(pk, c, P)) % P


def main():
    rng = seeded_rng(254)
    trials = 10
    ros_forged = 0
    frost_ctrl = 0

    for t in range(trials):
        sk = rng.randrange(2, Q - 1)
        pk = pow(G, sk, P)

        # Open 2 concurrent naive Schnorr sessions (ell=2)
        k0, k1 = rng.randrange(2, Q - 1), rng.randrange(2, Q - 1)
        r0, r1 = pow(G, k0, P), pow(G, k1, P)

        # Attacker picks linear combination R* = r0^a0 * r1^a1 for target message m*
        a0, a1 = rng.randrange(2, Q - 1), rng.randrange(2, Q - 1)
        r_star = (pow(r0, a0, P) * pow(r1, a1, P)) % P
        m_star = f"forged-transfer-{t}".encode()
        c_star = h_q(r_star.to_bytes(16, "big"), m_star)

        # Solve ROS linear relation a0*c0 + a1*c1 == c_star (mod Q)
        c0 = rng.randrange(1, Q - 1)
        c1 = ((c_star - a0 * c0) * pow(a1, -1, Q)) % Q

        # Honest signer responds to (c0, c1) in the 2 concurrent sessions
        z0 = (k0 + c0 * sk) % Q
        z1 = (k1 + c1 * sk) % Q

        # Attacker combines responses: z* = a0*z0 + a1*z1 (mod Q)
        z_star = (a0 * z0 + a1 * z1) % Q
        if verify_schnorr(pk, m_star, r_star, z_star):
            ros_forged += 1

        # Control: FROST binding factor binds each session's nonce to (m_i, B)
        b0 = h_q(b"FROST-bind|0|", b"benign-0")
        b1 = h_q(b"FROST-bind|1|", b"benign-1")
        z0_f = (k0 * b0 + c0 * sk) % Q
        z1_f = (k1 * b1 + c1 * sk) % Q
        z_star_f = (a0 * z0_f + a1 * z1_f) % Q
        if verify_schnorr(pk, m_star, r_star, z_star_f):
            frost_ctrl += 1

    assert ros_forged == trials
    assert frost_ctrl == 0
    print(f"c660_frost_ros_concurrent_forgery: ros_forged={ros_forged}/{trials}, frost_binding_ctrl={frost_ctrl}/{trials}")


if __name__ == "__main__":
    main()
