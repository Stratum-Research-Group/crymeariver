#!/usr/bin/env python3
"""
C1288: Cross-Chain Transaction Signature Replay vs. EIP-155 Chain-ID Domain Binding
==================================================================================
Demonstrates cross-chain replay when a transaction signature omits `chain_id`
from the signed preimage:
- A valid Ed25519 transaction signature on Chain A (`chain_id = 1`) verifies
  verbatim on Chain B (`chain_id = 61`) when `chain_id` is not bound into the
  signing preimage (`20/20` cross-chain replays accepted).
- Control: EIP-155 / domain-separated `chain_id` binding rejects `100%` of
  cross-chain replays (`0/20`).

Primitive : cross chain replay eip155
Technique : C1288: Cross-Chain Transaction Signature Replay vs. EIP-155 Chain-ID Domain Binding
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1288_cross_chain_replay_eip155.py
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
    rng = seeded_rng(305)
    trials = 20
    replayed_no_chain_id = 0
    replayed_eip155 = 0

    for i in range(trials):
        sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        pk = sk.public_key()
        tx_body = f"to=0xdeadbeef;value=100;nonce={i}".encode()

        # Vulnerable: no chain_id in signed preimage
        sig_v = sk.sign(tx_body)
        try:
            pk.verify(sig_v, tx_body)  # Replayed on Chain B!
            replayed_no_chain_id += 1
        except Exception:
            pass

        # Control: EIP-155 domain-separated chain_id binding
        sig_chain_a = sk.sign(b"CHAIN:1|" + tx_body)
        try:
            pk.verify(sig_chain_a, b"CHAIN:61|" + tx_body)  # Verified on Chain B -> REJECTS!
            replayed_eip155 += 1
        except Exception:
            pass

    assert replayed_no_chain_id == trials
    assert replayed_eip155 == 0
    print(f"c1288_cross_chain_replay_eip155: replayed={replayed_no_chain_id}/{trials}, eip155_ctrl={replayed_eip155}/{trials}")


if __name__ == "__main__":
    main()
