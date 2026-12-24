#!/usr/bin/env python3
"""
C1305: Hybrid File-Encryption (`age`-Style) File-Key Reuse
=========================================================
Vulnerable behavior:
  In `age`-style hybrid file encryption, each file gets a fresh 16-byte
  `file_key` and a 16-byte `stream_nonce` deriving `payload_key = HKDF(file_key, stream_nonce)`,
  and chunks are encrypted with sequential counter nonces `0, 1, 2, ...`.
  If a broken wrapper caches and reuses `(file_key, stream_nonce)` across
  two different files, chunk 0 of both files encrypts under the exact same
  `(payload_key, 0)` keystream, leaking `File1[0] ^ File2[0]` directly.

Fix:
  Generate a fresh CSPRNG `file_key` and `stream_nonce` for every single
  encrypted file so chunk-0 keystreams are independent across files.

Primitive : age stanza file key reuse cross file
Technique : C1305: Hybrid File-Encryption (`age`-Style) File-Key Reuse
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1305_age_stanza_file_key_reuse_cross_file.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def encrypt_chunk0(file_key: bytes, stream_nonce: bytes, chunk0: bytes) -> bytes:
    payload_key = hashlib.sha256(b"AGE-PAYLOAD|" + file_key + stream_nonce).digest()
    ks = hashlib.sha256(payload_key + (0).to_bytes(12, "big")).digest()[: len(chunk0)]
    return bytes(a ^ b for a, b in zip(chunk0, ks))


def main():
    rng = seeded_rng(464)
    f1 = b"CONFIDENTIAL_SALARY_SHEET_2026!!"
    f2 = b"PUBLIC_README_HEADER_TEXT_2026!!"

    # Vulnerable: reused (file_key, stream_nonce) across two files
    fk = rng.randbytes(16)
    sn = rng.randbytes(16)
    c1 = encrypt_chunk0(fk, sn, f1)
    c2 = encrypt_chunk0(fk, sn, f2)
    recovered_f1 = bytes(a ^ b ^ c for a, b, c in zip(c1, c2, f2))
    assert recovered_f1 == f1

    # Fixed: fresh CSPRNG (file_key, stream_nonce) per file
    fc1 = encrypt_chunk0(rng.randbytes(16), rng.randbytes(16), f1)
    fc2 = encrypt_chunk0(rng.randbytes(16), rng.randbytes(16), f2)
    assert bytes(a ^ b ^ c for a, b, c in zip(fc1, fc2, f2)) != f1

    print("c1305_age_stanza_file_key_reuse_cross_file: reused file_key+nonce leaked full chunk-0 plaintext, per-file CSPRNG fix isolates PASS")
    return {"vuln_leaked": True, "fixed_isolated": True}


if __name__ == "__main__":
    main()
