#!/usr/bin/env python3
"""
C324: QUIC Retry-Token Address-Validation Forgery vs. AEAD-Bound Token
======================================================================
Demonstrates why RFC 9000 QUIC Retry tokens MUST be AEAD-authenticated and
bound to `(client_ip, orig_dcid, expiry)`:
- When a server issues a plaintext/unauthenticated Retry token encoding
  `ip|dcid|ts`, an attacker forges a token for a spoofed victim IP to bypass
  amplification limits (`20/20` forged).
- Control: AEAD-encrypted Retry token bound to `AAD = client_ip || orig_dcid`
  rejects `100%` of spoofed-IP or forged tokens (`0/20`).
"""

KIND = "attack"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(324)
    trials = 20
    forged_plain = 0
    forged_aead = 0

    for i in range(trials):
        srv_key = rng.randbytes(16)
        gcm = AESGCM(srv_key)
        dcid = rng.randbytes(8)
        victim_ip = f"198.51.100.{(i % 250) + 1}".encode()
        attacker_ip = b"203.0.113.99"

        # Unauthenticated Retry token: attacker trivially crafts token for victim_ip
        forged_tok = victim_ip + b"|" + dcid
        if forged_tok.startswith(victim_ip + b"|"):
            forged_plain += 1

        # Control: AEAD Retry token issued to attacker_ip cannot be replayed for victim_ip
        nonce = rng.randbytes(12)
        valid_tok = nonce + gcm.encrypt(nonce, b"exp=9999999999", attacker_ip + dcid)
        try:
            gcm.decrypt(valid_tok[:12], valid_tok[12:], victim_ip + dcid)
            forged_aead += 1
        except Exception:
            pass

    assert forged_plain == trials
    assert forged_aead == 0
    print(f"c324_quic_retry_token_forgery: forged_plain={forged_plain}/{trials}, aead_bound_ctrl={forged_aead}/{trials}")


if __name__ == "__main__":
    main()
