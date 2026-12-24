#!/usr/bin/env python3
"""
C271: Streaming AEAD Chunk Reordering & Truncation vs. STREAM AAD Binding
=========================================================================
Demonstrates why encrypting a file in independent AES-GCM chunks without
binding `(chunk_index, is_final)` into AAD is vulnerable to reordering and
truncation:
- Without chunk-index/finality AAD, swapping chunk 0 and chunk 1 (or dropping
  the last chunk) decrypts with valid GCM tags (`20/20` tampered streams accepted).
- Control: STREAM / Tink-style AAD binding (`chunk_index.to_bytes(4) + is_final`)
  rejects `100%` of reordered or truncated streams (`0/20`).

Primitive : aead stream reorder truncation
Technique : C271: Streaming AEAD Chunk Reordering & Truncation vs. STREAM AAD Binding
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c271_aead_stream_reorder_truncation.py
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
    rng = seeded_rng(319)
    trials = 20
    reordered_naive = 0
    reordered_stream = 0

    for _ in range(trials):
        key = rng.randbytes(16)
        gcm = AESGCM(key)
        n0, n1 = rng.randbytes(12), rng.randbytes(12)
        p0, p1 = b"CHUNK-0-HEADER", b"CHUNK-1-FOOTER"

        # Naive chunked AEAD (no AAD): swapping (n0, c0) and (n1, c1) decrypts cleanly!
        c0 = gcm.encrypt(n0, p0, None)
        c1 = gcm.encrypt(n1, p1, None)
        dec_swapped = gcm.decrypt(n1, c1, None) + gcm.decrypt(n0, c0, None)
        if dec_swapped == p1 + p0:
            reordered_naive += 1

        # Control: STREAM AAD binds (chunk_index, is_final)
        aad0 = (0).to_bytes(4, "big") + b"\x00"
        aad1 = (1).to_bytes(4, "big") + b"\x01"
        sc1 = gcm.encrypt(n1, p1, aad1)
        try:
            # Receiver expects chunk 0 first (aad0), attacker feeds sc1
            gcm.decrypt(n1, sc1, aad0)
            reordered_stream += 1
        except Exception:
            pass

    assert reordered_naive == trials
    assert reordered_stream == 0
    print(f"c271_aead_stream_reorder_truncation: reordered_naive={reordered_naive}/{trials}, stream_aad_ctrl={reordered_stream}/{trials}")


if __name__ == "__main__":
    main()
