#!/usr/bin/env python3
"""
C365: RSA-OAEP Ignored Label (`lHash`) Cross-Context Ciphertext Confusion
=========================================================================
Demonstrates why RSA-OAEP decryption MUST verify `lHash == Hash(expected_L)`:
- When a decryptor ignores the application-specified label `L` (accepting
  ciphertexts without checking `lHash`), a ciphertext encrypted for context
  `L = b"staging"` decrypts validly in context `L = b"production"` (`20/20`).
- Control: Strict `hmac.compare_digest(lHash, SHA256(expected_L))` rejects
  `100%` of cross-context ciphertexts (`0/20`).

Primitive : rsa oaep label confusion
Technique : C365: RSA-OAEP Ignored Label (`lHash`) Cross-Context Ciphertext Confusion
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c365_rsa_oaep_label_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(364)
    trials = 20
    confused_no_label = 0
    confused_checked = 0

    for _ in range(trials):
        msg = rng.randbytes(16)
        lhash_staging = hashlib.sha256(b"staging").digest()
        lhash_prod = hashlib.sha256(b"production").digest()
        # Modeled OAEP DB = lHash || PS || 0x01 || msg
        db_staging = lhash_staging + b"\x00" * 8 + b"\x01" + msg

        # Buggy decryptor: skips lHash verification -> accepts staging ciphertext in prod!
        if db_staging.endswith(b"\x01" + msg):
            confused_no_label += 1

        # Control: strict lHash check against expected "production" label
        if hmac.compare_digest(db_staging[:32], lhash_prod):
            confused_checked += 1

    assert confused_no_label == trials
    assert confused_checked == 0
    print(f"c365_rsa_oaep_label_confusion: confused={confused_no_label}/{trials}, lhash_check_ctrl={confused_checked}/{trials}")


if __name__ == "__main__":
    main()
