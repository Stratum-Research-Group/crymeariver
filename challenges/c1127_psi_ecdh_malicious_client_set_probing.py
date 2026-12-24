#!/usr/bin/env python3
"""
C1127: ECDH-PSI Static-Key Membership Probing Attack
===================================================
Vulnerable behavior:
  In ECDH-based Private Set Intersection (PSI), the server blinds its
  private set `S` as `{ H(s)^{k_S} : s in S }` and evaluates the client's
  queries `H(c)^{k_C}` as `H(c)^{k_C * k_S}`. If the server reuses a
  static secret `k_S` across sessions, a malicious client who captured a
  previous blinded server set `B_S` can probe arbitrary candidate items
  `x*` in subsequent sessions (with `k_C = 1`), directly comparing
  `H(x*)^{k_S}` against `B_S` to enumerate the server's private database.

Fix:
  Sample a fresh ephemeral CSPRNG secret `k_S` per PSI session so blinded
  sets from earlier sessions cannot be correlated with later queries.

Primitive : psi ecdh malicious client set probing
Technique : C1127: ECDH-PSI Static-Key Membership Probing Attack
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c1127_psi_ecdh_malicious_client_set_probing.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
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
G = 4


def H_item(item: bytes) -> int:
    h = int.from_bytes(hashlib.sha256(b"PSI-H|" + item).digest(), "big") % Q
    return pow(G, h or 1, P)


def main():
    rng = seeded_rng(422)
    server_db = [b"alice@corp.internal", b"ceo@corp.internal", b"cfo@corp.internal"]
    candidates = [b"bob@corp.internal", b"alice@corp.internal", b"dave@corp.internal", b"ceo@corp.internal"]

    # Vulnerable: static k_S reused across sessions
    k_static = rng.randrange(2, Q)
    captured_blinded_db = {pow(H_item(s), k_static, P) for s in server_db}

    # Malicious client probes candidates in a second session with k_C = 1
    leaked_vuln = [c for c in candidates if pow(H_item(c), k_static, P) in captured_blinded_db]
    assert set(leaked_vuln) == {b"alice@corp.internal", b"ceo@corp.internal"}

    # Fix: fresh ephemeral k_S per session makes captured_blinded_db useless
    k_session2 = rng.randrange(2, Q)
    leaked_fixed = [c for c in candidates if pow(H_item(c), k_session2, P) in captured_blinded_db]
    assert len(leaked_fixed) == 0

    print(f"c1127_psi_ecdh_malicious_client_set_probing: static k_S leaked {len(leaked_vuln)}/2 private items, ephemeral per-session k_S fix leaked 0/2 PASS")
    return {"vuln_leaked": len(leaked_vuln), "fixed_leaked": len(leaked_fixed)}


if __name__ == "__main__":
    main()
