#!/usr/bin/env python3
"""
C1290: Hardware Enclave Remote-Attestation Quote Replay vs. Fresh Nonce Binding
==============================================================================
Demonstrates why SGX / SEV-SNP / TDX remote attestation verifiers MUST bind a
fresh verifier-generated challenge nonce into `quote.report_data`:
- Without checking `quote.report_data == verifier_nonce`, an attacker replays
  a stale signed quote from an older enclave session (`20/20` replays accepted).
- Control: Enforcing `hmac.compare_digest(quote.report_data, fresh_nonce)`
  rejects `100%` of replayed quotes (`0/20`).

Primitive : enclave attestation replay
Technique : C1290: Hardware Enclave Remote-Attestation Quote Replay vs. Fresh Nonce Binding
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1290_enclave_attestation_replay.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import hmac
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def verify_quote(att_pk, measurement: bytes, report_data: bytes, sig: bytes, expected_nonce: bytes | None) -> bool:
    try:
        att_pk.verify(sig, measurement + report_data)
    except Exception:
        return False
    if expected_nonce is not None and not hmac.compare_digest(report_data, expected_nonce):
        return False
    return True


def main():
    rng = seeded_rng(330)
    trials = 20
    replayed_no_nonce = 0
    replayed_with_nonce = 0

    for _ in range(trials):
        att_sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        att_pk = att_sk.public_key()
        measurement = rng.randbytes(32)
        stale_nonce = rng.randbytes(32)
        fresh_nonce = rng.randbytes(32)

        # Stale quote captured from an earlier session
        stale_sig = att_sk.sign(measurement + stale_nonce)

        if verify_quote(att_pk, measurement, stale_nonce, stale_sig, expected_nonce=None):
            replayed_no_nonce += 1
        if verify_quote(att_pk, measurement, stale_nonce, stale_sig, expected_nonce=fresh_nonce):
            replayed_with_nonce += 1

    assert replayed_no_nonce == trials
    assert replayed_with_nonce == 0
    print(f"c1290_enclave_attestation_replay: replayed={replayed_no_nonce}/{trials}, fresh_nonce_ctrl={replayed_with_nonce}/{trials}")


if __name__ == "__main__":
    main()
