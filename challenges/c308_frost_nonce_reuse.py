#!/usr/bin/env python3
"""
C308: 2-of-3 FROST (RFC 9591) Nonce-Reuse Key Recovery & Fresh-Nonce Control.
1. Loads official RFC 9591 Appendix E.5 FROST(secp256k1, SHA-256) test vectors,
   computes binding factors via RFC 9591 Section 4.4 / 6.5 (expand_message_xmd
   SHA-256), reproduces sig_share and aggregated signature byte-for-byte, and
   verifies via RFC 9591 Appendix B prime_order_verify (z*G == R + c*Y).
2. Runs a 5-seed VM-rollback nonce-reuse attack where P1 reuses (d_1, e_1)
   across 3 honest RFC 9591 signing sessions (each verified with Schnorr
   verify), solving the 3x3 linear system over F_Q to recover P1's long-term
   secret share s_1 (5/5), contrasted with a fresh-nonce negative control (0/5).
Seeds: [11, 22, 33, 44, 55].

Primitive : frost nonce reuse
Technique : C308: 2-of-3 FROST (RFC 9591) Nonce-Reuse Key Recovery & Fresh-Nonce Control.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c308_frost_nonce_reuse.py
Control   : see negative-control assertion in main()
"""

import hashlib
import json
import random
from pathlib import Path

KIND = "attack"
SEEDS = (11, 22, 33, 44, 55)

P_FIELD = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
Q = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G_PT = (GX, GY)
CTX = b"FROST-secp256k1-SHA256-v1"
FIXTURE = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "rfc9591_frost_secp256k1.json"


def ec_add(p1: tuple[int, int] | None, p2: tuple[int, int] | None) -> tuple[int, int] | None:
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P_FIELD == 0:
        return None
    if p1 == p2:
        lam = (3 * x1 * x1 * pow(2 * y1, -1, P_FIELD)) % P_FIELD
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P_FIELD)) % P_FIELD
    x3 = (lam * lam - x1 - x2) % P_FIELD
    y3 = (lam * (x1 - x3) - y1) % P_FIELD
    return (x3, y3)


def ec_mul(k: int, pt: tuple[int, int] | None = G_PT) -> tuple[int, int] | None:
    k %= Q
    res = None
    cur = pt
    while k:
        if k & 1:
            res = ec_add(res, cur)
        cur = ec_add(cur, cur)
        k >>= 1
    return res


def serialize_element(pt: tuple[int, int] | None) -> bytes:
    if pt is None:
        raise ValueError("Cannot serialize point at infinity")
    x, y = pt
    return (b"\x02" if y % 2 == 0 else b"\x03") + x.to_bytes(32, "big")


def serialize_scalar(s: int) -> bytes:
    return (s % Q).to_bytes(32, "big")


def expand_message_xmd_sha256(msg: bytes, dst: bytes, len_in_bytes: int = 48) -> bytes:
    dst_prime = dst + bytes([len(dst)])
    z_pad = bytes(64)
    l_i_b_str = len_in_bytes.to_bytes(2, "big")
    b0 = hashlib.sha256(z_pad + msg + l_i_b_str + b"\x00" + dst_prime).digest()
    b1 = hashlib.sha256(b0 + b"\x01" + dst_prime).digest()
    b2 = hashlib.sha256(bytes(a ^ b for a, b in zip(b0, b1)) + b"\x02" + dst_prime).digest()
    return (b1 + b2)[:len_in_bytes]


def h1_rho(m: bytes) -> int:
    return int.from_bytes(expand_message_xmd_sha256(m, CTX + b"rho", 48), "big") % Q


def h2_chal(m: bytes) -> int:
    return int.from_bytes(expand_message_xmd_sha256(m, CTX + b"chal", 48), "big") % Q


def h4_msg(m: bytes) -> bytes:
    return hashlib.sha256(CTX + b"msg" + m).digest()


def h5_com(m: bytes) -> bytes:
    return hashlib.sha256(CTX + b"com" + m).digest()


def encode_group_commitment_list(
    comm_list: list[tuple[int, tuple[int, int], tuple[int, int]]],
) -> bytes:
    out = bytearray()
    for ident, hiding_comm, binding_comm in sorted(comm_list, key=lambda item: item[0]):
        out.extend(serialize_scalar(ident))
        out.extend(serialize_element(hiding_comm))
        out.extend(serialize_element(binding_comm))
    return bytes(out)


def compute_binding_factors(
    gpk: tuple[int, int],
    comm_list: list[tuple[int, int] | tuple],
    msg: bytes,
) -> dict[int, int]:
    sorted_list = sorted(comm_list, key=lambda item: item[0])
    prefix = serialize_element(gpk) + h4_msg(msg) + h5_com(encode_group_commitment_list(sorted_list))
    return {ident: h1_rho(prefix + serialize_scalar(ident)) for ident, _, _ in sorted_list}


def lagrange_coeff(participants: list[int], ident: int) -> int:
    num, den = 1, 1
    for p_j in participants:
        if p_j == ident:
            continue
        num = (num * p_j) % Q
        den = (den * (p_j - ident)) % Q
    return (num * pow(den, -1, Q)) % Q


def frost_session(
    gpk: tuple[int, int],
    msg: bytes,
    signers: dict[int, tuple[int, int, int]],
) -> tuple[tuple[int, int], int, dict[int, int], dict[int, int], int]:
    """Run full 2-round RFC 9591 FROST signing session; returns (R, z, z_shares, rhos, c)."""
    participants = sorted(signers.keys())
    comm_list = [(i, ec_mul(signers[i][0]), ec_mul(signers[i][1])) for i in participants]
    rhos = compute_binding_factors(gpk, comm_list, msg)
    r_group = None
    for i, d_comm, e_comm in comm_list:
        r_group = ec_add(r_group, ec_add(d_comm, ec_mul(rhos[i], e_comm)))
    assert r_group is not None
    c = h2_chal(serialize_element(r_group) + serialize_element(gpk) + msg)
    z_shares: dict[int, int] = {}
    for i in participants:
        d_i, e_i, s_i = signers[i]
        lam_i = lagrange_coeff(participants, i)
        z_shares[i] = (d_i + e_i * rhos[i] + lam_i * s_i * c) % Q
    z_total = sum(z_shares.values()) % Q
    return r_group, z_total, z_shares, rhos, c


def schnorr_verify(gpk: tuple[int, int], msg: bytes, r_pt: tuple[int, int], z: int) -> bool:
    """RFC 9591 Appendix B prime_order_verify: z * G == R + c * PK."""
    c = h2_chal(serialize_element(r_pt) + serialize_element(gpk) + msg)
    lhs = ec_mul(z)
    rhs = ec_add(r_pt, ec_mul(c, gpk))
    return lhs is not None and lhs == rhs


def recover_share_from_3_reused_sessions(
    records: list[tuple[int, int, int]],
    lam_1: int,
) -> int:
    """Solve 3x3 linear system z_j = d_1 + rho_j * e_1 + (lam_1 * c_j) * s_1 (mod Q)."""
    (z1, rho1, c1), (z2, rho2, c2), (z3, rho3, c3) = records
    dz21 = (z2 - z1) % Q
    dz31 = (z3 - z1) % Q
    dr21 = (rho2 - rho1) % Q
    dr31 = (rho3 - rho1) % Q
    dc21 = (lam_1 * (c2 - c1)) % Q
    dc31 = (lam_1 * (c3 - c1)) % Q
    det = (dr21 * dc31 - dr31 * dc21) % Q
    return ((dr21 * dz31 - dr31 * dz21) * pow(det, -1, Q)) % Q


def verify_rfc9591_vector() -> None:
    vec = json.loads(FIXTURE.read_text(encoding="utf-8"))
    gsk = int(vec["group_secret_key"], 16)
    gpk = ec_mul(gsk)
    assert gpk is not None
    assert serialize_element(gpk).hex() == vec["group_public_key"]

    msg = bytes.fromhex(vec["message"])
    r1_1 = vec["round_one"]["1"]
    r1_3 = vec["round_one"]["3"]
    signers = {
        1: (int(r1_1["hiding_nonce"], 16), int(r1_1["binding_nonce"], 16), int(vec["shares"]["1"], 16)),
        3: (int(r1_3["hiding_nonce"], 16), int(r1_3["binding_nonce"], 16), int(vec["shares"]["3"], 16)),
    }
    r_pt, z_tot, z_shares, rhos, _ = frost_session(gpk, msg, signers)
    assert f"{rhos[1]:064x}" == r1_1["binding_factor"]
    assert f"{rhos[3]:064x}" == r1_3["binding_factor"]
    assert f"{z_shares[1]:064x}" == vec["round_two"]["1"]
    assert f"{z_shares[3]:064x}" == vec["round_two"]["3"]
    sig_bytes = serialize_element(r_pt) + serialize_scalar(z_tot)
    assert sig_bytes.hex() == vec["sig"]
    assert schnorr_verify(gpk, msg, r_pt, z_tot)
    assert not schnorr_verify(gpk, msg + b"!", r_pt, z_tot)


def main() -> None:
    verify_rfc9591_vector()

    recovered_ok = 0
    control_ok = 0
    participants = [1, 2]
    lam_1 = lagrange_coeff(participants, 1)

    for seed in SEEDS:
        rng = random.Random(seed)
        a0 = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        s1_share = (a0 + a1 * 1) % Q
        s2_share = (a0 + a1 * 2) % Q
        gpk = ec_mul(a0)
        assert gpk is not None

        # Vulnerable arm: P1 rolls back VM state and reuses (d1, e1) across 3 sessions
        d1_reused = rng.randrange(1, Q)
        e1_reused = rng.randrange(1, Q)
        reused_records: list[tuple[int, int, int]] = []
        for sess in range(3):
            msg = f"frost-rollback-{seed}-{sess}".encode()
            d2, e2 = rng.randrange(1, Q), rng.randrange(1, Q)
            r_pt, z_tot, z_shares, rhos, c = frost_session(
                gpk,
                msg,
                {1: (d1_reused, e1_reused, s1_share), 2: (d2, e2, s2_share)},
            )
            assert schnorr_verify(gpk, msg, r_pt, z_tot)
            reused_records.append((z_shares[1], rhos[1], c))

        s1_rec = recover_share_from_3_reused_sessions(reused_records, lam_1)
        if s1_rec == s1_share:
            recovered_ok += 1

        # Negative control: fresh (d1, e1) per session passes Schnorr verify and blocks recovery
        fresh_records: list[tuple[int, int, int]] = []
        for sess in range(3):
            msg = f"frost-fresh-{seed}-{sess}".encode()
            d1_f, e1_f = rng.randrange(1, Q), rng.randrange(1, Q)
            d2_f, e2_f = rng.randrange(1, Q), rng.randrange(1, Q)
            r_pt, z_tot, z_shares, rhos, c = frost_session(
                gpk,
                msg,
                {1: (d1_f, e1_f, s1_share), 2: (d2_f, e2_f, s2_share)},
            )
            assert schnorr_verify(gpk, msg, r_pt, z_tot)
            fresh_records.append((z_shares[1], rhos[1], c))

        if recover_share_from_3_reused_sessions(fresh_records, lam_1) == s1_share:
            control_ok += 1

    assert recovered_ok == len(SEEDS)
    assert control_ok == 0
    print(
        f"C308 FROST (RFC 9591 KAT + Schnorr verify): {recovered_ok}/{len(SEEDS)} shares recovered, "
        f"fresh-nonce control={control_ok}/{len(SEEDS)} PASS"
    )


if __name__ == "__main__":
    main()
