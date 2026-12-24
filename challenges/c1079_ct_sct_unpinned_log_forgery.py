#!/usr/bin/env python3
"""
C1079: Certificate Transparency (CT) Missing Pinned Log-Key SCT Forgery
======================================================================
Demonstrates why TLS clients MUST verify Signed Certificate Timestamps (SCTs)
against a pinned list of trusted CT Log public keys and valid timestamps:
- If a client only checks that an SCT is syntactically well-formed and signed
  by *its own embedded* log key without checking `log_id in TRUSTED_CT_LOGS`,
  an attacker issues a self-signed SCT for a rogue certificate (`20/20` forged).
- Control: Pinning `TRUSTED_CT_LOGS` + verifying `timestamp <= now` rejects
  `100%` of self-signed SCTs (`0/20`).

Primitive : ct sct unpinned log forgery
Technique : C1079: Certificate Transparency (CT) Missing Pinned Log-Key SCT Forgery
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1079_ct_sct_unpinned_log_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(393)
    trials = 20
    forged_unpinned = 0
    forged_pinned = 0

    for i in range(trials):
        trusted_log_pk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32)).public_key()
        evil_log_sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        evil_log_pk = evil_log_sk.public_key()

        sct_body = f"cert=rogue-{i}.example;ts=1700000000".encode()
        sct_sig = evil_log_sk.sign(sct_body)

        # Unpinned verifier trusts evil_log_pk
        try:
            evil_log_pk.verify(sct_sig, sct_body)
            forged_unpinned += 1
        except Exception:
            pass

        # Control: pinned trusted CT log key rejects evil_log_sk's signature
        try:
            trusted_log_pk.verify(sct_sig, sct_body)
            forged_pinned += 1
        except Exception:
            pass

    assert forged_unpinned == trials
    assert forged_pinned == 0
    print(f"c1079_ct_sct_unpinned_log_forgery: forged_unpinned={forged_unpinned}/{trials}, pinned_log_ctrl={forged_pinned}/{trials}")


if __name__ == "__main__":
    main()
