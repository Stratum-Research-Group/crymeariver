#!/usr/bin/env python3
"""
C463: QROM Fiat-Shamir Non-Collapsing Commitment Forgery
========================================================
In the Quantum Random Oracle Model (QROM), Fiat-Shamir soundness requires the
underlying commitment scheme to be *collapsing* (a quantum-safe strengthening
of binding). If the commitment is non-injective / colliding (e.g. truncating or
ignoring high bits), a prover can open a single commitment to multiple distinct
responses after seeing the challenge.
Fix: use a full-width collision-resistant / collapsing hash commitment (SHA-256).
"""

KIND = "model"
import hashlib


def commit_vuln(val: bytes) -> bytes:
    # Broken commitment: only commits to the first 2 bytes!
    return hashlib.sha256(val[:2]).digest()


def commit_collapsing(val: bytes) -> bytes:
    return hashlib.sha256(val).digest()


def main():
    w1 = b"OK_witness_branch_A"
    w2 = b"OK_witness_branch_B"
    assert w1 != w2

    # Vulnerable non-binding commitment allows equivocation after challenge!
    assert commit_vuln(w1) == commit_vuln(w2)

    # Collapsing SHA-256 commitment binds full witness
    assert commit_collapsing(w1) != commit_collapsing(w2)

    print(
        "c659_pqc_qrom_fiat_shamir_rewinding_trapdoor: non-binding commitment equivocated across "
        "distinct openings; full SHA-256 collapsing commitment binds PASS"
    )
    return {"challenge": "C463", "status": "PASS"}


if __name__ == "__main__":
    main()
