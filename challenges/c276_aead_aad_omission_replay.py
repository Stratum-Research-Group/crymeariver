#!/usr/bin/env python3
"""
C276: AEAD Unauthenticated Associated-Data (AAD) Omission Cross-Tenant Replay
=============================================================================
Demonstrates why multi-tenant AEAD encryption MUST bind routing/context
metadata (`tenant_id || record_type`) into the AAD parameter:
- When an application encrypts a payload with `AESGCM.encrypt(nonce, pt, None)`
  (omitting `tenant_id` from AAD), an attacker replays a valid ciphertext from
  `tenant=A` into `tenant=B` and decrypts it cleanly (`20/20` replays).
- Control: Passing `aad = f"tenant={tenant_id}".encode()` rejects `100%` of
  cross-tenant replays (`0/20`).

Primitive : aead aad omission replay
Technique : C276: AEAD Unauthenticated Associated-Data (AAD) Omission Cross-Tenant Replay
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c276_aead_aad_omission_replay.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(361)
    trials = 20
    replayed_no_aad = 0
    replayed_with_aad = 0

    for _ in range(trials):
        gcm = AESGCM(rng.randbytes(16))
        nonce = rng.randbytes(12)
        pt = b"balance=100000"

        # Without AAD: tenant-A ciphertext decrypts validly under tenant-B context!
        ct_no_aad = gcm.encrypt(nonce, pt, None)
        if gcm.decrypt(nonce, ct_no_aad, None) == pt:
            replayed_no_aad += 1

        # Control: tenant-bound AAD rejects cross-tenant replay
        ct_aad = gcm.encrypt(nonce, pt, b"tenant=A")
        try:
            gcm.decrypt(nonce, ct_aad, b"tenant=B")
            replayed_with_aad += 1
        except Exception:
            pass

    assert replayed_no_aad == trials
    assert replayed_with_aad == 0
    print(f"c276_aead_aad_omission_replay: replayed_no_aad={replayed_no_aad}/{trials}, aad_bound_ctrl={replayed_with_aad}/{trials}")


if __name__ == "__main__":
    main()
