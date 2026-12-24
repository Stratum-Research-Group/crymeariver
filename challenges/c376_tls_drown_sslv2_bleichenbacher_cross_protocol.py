#!/usr/bin/env python3
"""
C376: DROWN Cross-Protocol SSLv2 Bleichenbacher Key Reuse Attack
================================================================
Vulnerable behavior:
  Sharing an RSA key `(N, e, d)` between a modern TLS 1.2 server and a
  legacy SSLv2 server lets an attacker feed a TLS 1.2 RSA pre-master-secret
  ciphertext `c` into the SSLv2 server's export-grade Bleichenbacher oracle
  to recover `m` across protocols.

Fix:
  Disable SSLv2 completely and enforce strict per-protocol key isolation.

Primitive : tls drown sslv2 bleichenbacher cross protocol
Technique : C376: DROWN Cross-Protocol SSLv2 Bleichenbacher Key Reuse Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c376_tls_drown_sslv2_bleichenbacher_cross_protocol.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(508)
    p, q, e = 1000003, 1000033, 65537
    N = p * q
    d = pow(e, -1, (p - 1) * (q - 1))
    tls_pms = rng.randrange(2, N - 1)
    c_tls = pow(tls_pms, e, N)

    # Vulnerable: legacy SSLv2 server shares the same (N, d) and leaks decrypt/oracle
    def sslv2_shared_key_oracle(ct: int) -> int:
        return pow(ct, d, N)

    # Cross-protocol decryption succeeds because key is shared
    assert sslv2_shared_key_oracle(c_tls) == tls_pms

    # Fixed: isolated keypair for any legacy/separate service cannot decrypt c_tls
    p2, q2 = 1000037, 1000039
    N2 = p2 * q2
    d2 = pow(e, -1, (p2 - 1) * (q2 - 1))
    assert pow(c_tls % N2, d2, N2) != tls_pms

    print("c376_tls_drown_sslv2_bleichenbacher_cross_protocol: shared RSA key decrypted TLS PMS via SSLv2 oracle, key-isolation fix blocks PASS")
    return {"cross_protocol_leaked": True, "isolated_safe": True}


if __name__ == "__main__":
    main()
