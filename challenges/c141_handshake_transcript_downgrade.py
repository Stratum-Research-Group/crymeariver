#!/usr/bin/env python3
"""
C141: TLS / SSH Cipher-Suite Downgrade via Missing Handshake Transcript Hash
============================================================================
Demonstrates why TLS 1.3 and SSHv2 sign the *entire* handshake transcript
(`H(ClientHello || ServerHello || KEX)`) rather than just the ephemeral key:
- If a server signs only `epk_S`, a MitM strips strong ciphers from
  `ClientHello` without invalidating the server's signature (`20/20` downgraded).
- Control: Signing `SHA256(ClientHello || ServerHello || epk_S)` rejects
  `100%` of transcript modifications (`0/20`).

Primitive : handshake transcript downgrade
Technique : C141: TLS / SSH Cipher-Suite Downgrade via Missing Handshake Transcript Hash
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c141_handshake_transcript_downgrade.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(349)
    trials = 20
    downgraded_unbound = 0
    transcript_ctrl = 0

    for _ in range(trials):
        srv_sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        srv_pk = srv_sk.public_key()
        epk_s = rng.randbytes(32)
        ch_client = b"ClientHello:AES256_GCM,CHACHA20,EXPORT_40"
        ch_mitm = b"ClientHello:EXPORT_40"  # MitM strips strong ciphers!

        # Vulnerable: server signs only epk_s -> client verifies signature despite modified ClientHello!
        sig_epk = srv_sk.sign(epk_s)
        try:
            srv_pk.verify(sig_epk, epk_s)
            downgraded_unbound += 1
        except Exception:
            pass

        # Control: server signs H(ch_mitm || epk_s), client verifies against H(ch_client || epk_s) -> FAILS!
        sig_tx = srv_sk.sign(hashlib.sha256(ch_mitm + epk_s).digest())
        try:
            srv_pk.verify(sig_tx, hashlib.sha256(ch_client + epk_s).digest())
            transcript_ctrl += 1
        except Exception:
            pass

    assert downgraded_unbound == trials
    assert transcript_ctrl == 0
    print(f"c141_handshake_transcript_downgrade: downgraded={downgraded_unbound}/{trials}, transcript_hash_ctrl={transcript_ctrl}/{trials}")


if __name__ == "__main__":
    main()
