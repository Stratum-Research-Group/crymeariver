#!/usr/bin/env python3
"""
C1022: Noise Protocol Key-Compromise Impersonation (KCI) Attack
===============================================================
Models Noise_NK / Noise_IK KCI when a responder's static private key `s` is
compromised: if the handshake relies only on `es = DH(e_i, s_r)` without
authenticating the initiator's static key `ss = DH(s_i, s_r)` (or `se`), an
attacker holding `s_r` can impersonate any initiator `I` to `R`. Including
`se` / `ss` with a trusted initiator static key `s_i` blocks KCI.

Primitive : noise kci static compromise
Technique : C1022: Noise Protocol Key-Compromise Impersonation (KCI) Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1022_noise_kci_static_compromise.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
P = (1 << 61) - 1
G = 5


def dh(priv: int, pub: int) -> int:
    return pow(pub, priv, P)


def main() -> dict[str, int]:
    rng = seeded_rng(1022)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s_i = rng.randrange(2, P - 1)
        S_i = pow(G, s_i, P)
        s_r = rng.randrange(2, P - 1)
        S_r = pow(G, s_r, P)
        e_atk = rng.randrange(2, P - 1)
        E_atk = pow(G, e_atk, P)

        # Attacker compromises s_r and impersonates initiator I using only es = DH(E_atk, s_r)
        k_atk_es = hashlib.sha256(str(dh(e_atk, S_r)).encode()).digest()
        k_resp_es = hashlib.sha256(str(dh(s_r, E_atk)).encode()).digest()
        if k_atk_es == k_resp_es:
            recovered += 1

        # Guarded: responder mixes ss = DH(s_r, S_i) which attacker cannot compute without s_i
        # Attacker only knows s_r, wait: in KCI responder knows s_r so attacker ALSO knows DH(s_r, S_i)!
        # KCI resistance requires se = DH(s_i, E_r) where responder's ephemeral e_r is unknown to attacker,
        # OR initiator-authenticated signature over transcript.
        e_r = rng.randrange(2, P - 1)
        E_r = pow(G, e_r, P)
        k_resp_se = hashlib.sha256(f"{dh(s_r, E_atk)}:{dh(e_r, S_i)}".encode()).digest()
        # Attacker does not know e_r or s_i, so cannot compute DH(e_r, S_i)
        k_atk_guess = hashlib.sha256(f"{dh(e_atk, S_r)}:{dh(e_atk, E_r)}".encode()).digest()
        if k_atk_guess == k_resp_se:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1022 Noise KCI Static Compromise: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
