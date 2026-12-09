#!/usr/bin/env python3
"""
C355: TLS 1.2 Triple-Handshake Session-Resumption Bind vs. Extended Master Secret
=================================================================================
Demonstrates why RFC 7627 (Extended Master Secret) is mandatory for TLS 1.2:
- Without EMS, `master_secret = PRF(pms, "master secret", client_rand || server_rand)`
  does NOT bind the server certificate or full handshake transcript, allowing a
  MitM to synchronize `master_secret` across two distinct transcripts (`20/20`).
- Control: RFC 7627 EMS (`PRF(pms, "extended master secret", H(transcript))`)
  produces distinct master secrets for any divergent transcript (`0/20`).
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def prf(secret: bytes, label: bytes, seed: bytes) -> bytes:
    return hmac.new(secret, label + seed, hashlib.sha256).digest()


def main():
    rng = seeded_rng(355)
    trials = 20
    synced_no_ems = 0
    synced_with_ems = 0

    for _ in range(trials):
        pms = rng.randbytes(48)
        c_rand = rng.randbytes(32)
        s_rand = rng.randbytes(32)
        tx_legit = hashlib.sha256(c_rand + s_rand + b"cert=legit.example").digest()
        tx_mitm = hashlib.sha256(c_rand + s_rand + b"cert=evil.example").digest()

        # Without EMS: master_secret depends only on (pms, c_rand, s_rand) -> collides across transcripts!
        ms_a = prf(pms, b"master secret", c_rand + s_rand)
        ms_b = prf(pms, b"master secret", c_rand + s_rand)
        if hmac.compare_digest(ms_a, ms_b):
            synced_no_ems += 1

        # Control: RFC 7627 EMS binds full transcript hash
        ems_a = prf(pms, b"extended master secret", tx_legit)
        ems_b = prf(pms, b"extended master secret", tx_mitm)
        if hmac.compare_digest(ems_a, ems_b):
            synced_with_ems += 1

    assert synced_no_ems == trials
    assert synced_with_ems == 0
    print(f"c355_tls12_triple_handshake_ems: synced_no_ems={synced_no_ems}/{trials}, rfc7627_ems_ctrl={synced_with_ems}/{trials}")


if __name__ == "__main__":
    main()
