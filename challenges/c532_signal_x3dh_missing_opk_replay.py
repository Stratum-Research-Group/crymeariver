#!/usr/bin/env python3
"""
C532: Signal X3DH Missing One-Time Prekey (OPK) Handshake Replay
================================================================
Vulnerable behavior:
  In Signal's X3DH key agreement, if the server strips the receiver's
  one-time prekey `OPK_B` (falling back to 3-DH using only `IK_A`,
  `EK_A`, and `SPK_B`), and the receiver does not maintain a replay
  cache of `(IK_A, EK_A)` on initial messages, an active network
  attacker can replay Alice's initial handshake packet to Bob. Bob
  derives the exact same session root key `SK` twice, enabling duplicate
  session injection / state-desync attacks.

Fix:
  Enforce a receiver-side `(IK_A, EK_A)` replay cache for initial X3DH
  messages and reject any replayed ephemeral key immediately.

Primitive : signal x3dh missing opk replay
Technique : C532: Signal X3DH Missing One-Time Prekey (OPK) Handshake Replay
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c532_signal_x3dh_missing_opk_replay.py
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


def dh(priv: int, pub: int) -> bytes:
    return pow(pub, priv, P).to_bytes(8, "big")


def x3dh_kdf(dh1: bytes, dh2: bytes, dh3: bytes, dh4: bytes = b"") -> bytes:
    return hashlib.sha256(b"X3DH-SK|" + dh1 + dh2 + dh3 + dh4).digest()


class VulnerableX3DHReceiver:
    def __init__(self, ik_priv: int, spk_priv: int):
        self.ik_priv = ik_priv
        self.spk_priv = spk_priv

    def accept_initial(self, ik_a_pub: int, ek_a_pub: int) -> bytes:
        # Missing OPK + no replay cache on (ik_a_pub, ek_a_pub)
        dh1 = dh(self.spk_priv, ik_a_pub)
        dh2 = dh(self.ik_priv, ek_a_pub)
        dh3 = dh(self.spk_priv, ek_a_pub)
        return x3dh_kdf(dh1, dh2, dh3)


class FixedX3DHReceiver(VulnerableX3DHReceiver):
    def __init__(self, ik_priv: int, spk_priv: int):
        super().__init__(ik_priv, spk_priv)
        self.seen_ephemerals: set[tuple[int, int]] = set()

    def accept_initial(self, ik_a_pub: int, ek_a_pub: int) -> bytes:
        key_id = (ik_a_pub, ek_a_pub)
        if key_id in self.seen_ephemerals:
            raise ValueError("Replayed X3DH ephemeral key rejected")
        self.seen_ephemerals.add(key_id)
        return super().accept_initial(ik_a_pub, ek_a_pub)


def main():
    rng = seeded_rng(412)
    ik_a = rng.randrange(2, Q)
    ek_a = rng.randrange(2, Q)
    ik_b = rng.randrange(2, Q)
    spk_b = rng.randrange(2, Q)

    ik_a_pub, ek_a_pub = pow(G, ik_a, P), pow(G, ek_a, P)

    # Vulnerable: replay of Alice's initial handshake derives identical SK
    bob_vuln = VulnerableX3DHReceiver(ik_b, spk_b)
    sk1 = bob_vuln.accept_initial(ik_a_pub, ek_a_pub)
    sk2_replay = bob_vuln.accept_initial(ik_a_pub, ek_a_pub)
    assert sk1 == sk2_replay

    # Fixed: replay cache rejects second handshake with same (IK_A, EK_A)
    bob_fix = FixedX3DHReceiver(ik_b, spk_b)
    assert bob_fix.accept_initial(ik_a_pub, ek_a_pub) == sk1
    replayed_rejected = False
    try:
        bob_fix.accept_initial(ik_a_pub, ek_a_pub)
    except ValueError:
        replayed_rejected = True
    assert replayed_rejected

    print("c532_signal_x3dh_missing_opk_replay: stripped-OPK X3DH replay derived identical SK, replay-cache fix rejects PASS")
    return {"replay_succeeded_vuln": True, "replay_rejected_fixed": True}


if __name__ == "__main__":
    main()
