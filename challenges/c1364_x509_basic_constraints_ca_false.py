#!/usr/bin/env python3
"""
C1364: X.509 Certificate Chain `BasicConstraints(CA:FALSE)` Leaf-as-CA Bypass
============================================================================
Demonstrates why X.509 chain validators MUST enforce `BasicConstraints(ca=True)`
and `KeyUsage(keyCertSign=True)` on every intermediate certificate:
- When a validator checks only cryptographic signatures along the chain
  (`Root -> Leaf(CA:FALSE) -> Rogue`), any end-entity leaf certificate can
  sign arbitrary rogue sub-certificates (`20/20` bypassed).
- Control: Enforcing `BasicConstraints(ca=True)` on all non-leaf certificates
  rejects `100%` of leaf-signed chains (`0/20`).

Primitive : x509 basic constraints ca false
Technique : C1364: X.509 Certificate Chain `BasicConstraints(CA:FALSE)` Leaf-as-CA Bypass
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1364_x509_basic_constraints_ca_false.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def verify_chain(root_pk, inter_cert: dict, rogue_cert: dict, *, check_ca: bool) -> bool:
    try:
        root_pk.verify(inter_cert["sig"], inter_cert["tbs"])
        inter_cert["pk"].verify(rogue_cert["sig"], rogue_cert["tbs"])
    except Exception:
        return False
    if check_ca and not inter_cert["is_ca"]:
        return False
    return True


def main():
    rng = seeded_rng(369)
    trials = 20
    bypassed_no_ca = 0
    bypassed_strict = 0

    for i in range(trials):
        root_sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        leaf_sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        rogue_sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))

        leaf_tbs = f"CN=attacker-{i}.example;CA=FALSE".encode()
        inter_cert = {"pk": leaf_sk.public_key(), "tbs": leaf_tbs, "sig": root_sk.sign(leaf_tbs), "is_ca": False}
        rogue_tbs = f"CN=bank-{i}.example;CA=FALSE".encode()
        rogue_cert = {"pk": rogue_sk.public_key(), "tbs": rogue_tbs, "sig": leaf_sk.sign(rogue_tbs), "is_ca": False}

        if verify_chain(root_sk.public_key(), inter_cert, rogue_cert, check_ca=False):
            bypassed_no_ca += 1
        if verify_chain(root_sk.public_key(), inter_cert, rogue_cert, check_ca=True):
            bypassed_strict += 1

    assert bypassed_no_ca == trials
    assert bypassed_strict == 0
    print(f"c1364_x509_basic_constraints_ca_false: bypassed={bypassed_no_ca}/{trials}, ca_check_ctrl={bypassed_strict}/{trials}")


if __name__ == "__main__":
    main()
