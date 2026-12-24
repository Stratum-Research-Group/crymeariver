#!/usr/bin/env python3
"""
C1121: OPAQUE / OPRF Unblinded Client Offline Dictionary & Linkability
=====================================================================
Vulnerable behavior:
  In an Oblivious PRF (OPRF) used inside OPAQUE PAKE, the client must
  blind its password hash as `X = H(pw)^r mod P` using a fresh random
  scalar `r` before sending `X` to the server, then unblind `Y = X^k`
  via `Y^{r^{-1}} = H(pw)^k`. If the client omits blinding (`r = 1`),
  the server (or any eavesdropper) immediately observes `H(pw)` directly,
  linking identical passwords across accounts and enabling an instant
  offline dictionary attack.

Fix:
  Enforce fresh CSPRNG multiplicative blinding `r in [2, Q-1]` on every
  OPRF request so the server's view `H(pw)^r` is uniformly random and
  unlinkable across sessions and users.

Primitive : opaque pake unmasked oprf offline dict
Technique : C1121: OPAQUE / OPRF Unblinded Client Offline Dictionary & Linkability
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c1121_opaque_pake_unmasked_oprf_offline_dict.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "toy"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4  # Order-Q generator mod P


def H_to_group(pw: bytes) -> int:
    h = int.from_bytes(hashlib.sha256(b"OPRF-H|" + pw).digest(), "big") % Q
    return pow(G, h or 1, P)


def oprf_eval_server(k: int, blinded_elem: int) -> int:
    return pow(blinded_elem, k, P)


def main():
    rng = seeded_rng(405)
    server_k = rng.randrange(2, Q)
    dictionary = [b"password123", b"qwerty2026", b"letmein!", b"hunter2", b"admin1234"]
    alice_pw = b"hunter2"
    bob_pw = b"hunter2"

    # Vulnerable: unblinded OPRF (r = 1)
    alice_req_vuln = H_to_group(alice_pw)
    bob_req_vuln = H_to_group(bob_pw)
    assert alice_req_vuln == bob_req_vuln, "Unblinded requests leak cross-account password equality"

    # Server/eavesdropper runs offline dictionary attack on alice_req_vuln
    dict_table = {H_to_group(w): w for w in dictionary}
    cracked = dict_table.get(alice_req_vuln)
    assert cracked == alice_pw

    # Fixed: properly blinded OPRF with fresh random r per session
    r_alice = rng.randrange(2, Q)
    r_bob = rng.randrange(2, Q)
    alice_req_fix = pow(H_to_group(alice_pw), r_alice, P)
    bob_req_fix = pow(H_to_group(bob_pw), r_bob, P)

    # Requests are unlinkable and not in dictionary table (0 blinded dictionary hits)
    blinded_ctrl_collision = alice_req_fix == bob_req_fix
    blinded_ctrl_cracked = alice_req_fix in dict_table
    assert not blinded_ctrl_collision
    assert not blinded_ctrl_cracked

    # Unblinding still recovers the exact OPRF output H(pw)^k
    y_alice = oprf_eval_server(server_k, alice_req_fix)
    unblinded_alice = pow(y_alice, pow(r_alice, -1, Q), P)
    expected_out = pow(H_to_group(alice_pw), server_k, P)
    assert unblinded_alice == expected_out

    print("c1121_opaque_pake_unmasked_oprf_offline_dict: unblinded OPRF leaked equality & cracked pw, blinded OPRF fix unlinkable PASS")
    return {"cracked": True, "blinded_unlinkable": True}


if __name__ == "__main__":
    main()
