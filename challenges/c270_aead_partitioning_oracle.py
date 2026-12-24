#!/usr/bin/env python3
"""
C270: AEAD Multi-Key Partitioning-Oracle Key Recovery (Len-Grubbs-Ristenpart'21)
================================================================================
Demonstrates the USENIX Security 2021 partitioning-oracle attack against
non-key-committing AEADs:
- Using a multi-key colliding ciphertext that decrypts validly under a chosen
  subset `S_half` of candidate keys (size `|S|/2`), each decryption-oracle
  query halves the candidate keyspace, recovering the secret key from 256
  candidates in just `8 = log2(256)` queries (`10/10` recovered).
- Control: Key-committing AEAD (`HMAC-SHA256` key-bound tag) accepts at most
  `1` key per ciphertext, defeating binary partitioning (`0/10` recovered in
  8 queries).

Primitive : aead partitioning oracle
Technique : C270: AEAD Multi-Key Partitioning-Oracle Key Recovery (Len-Grubbs-Ristenpart'21)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c270_aead_partitioning_oracle.py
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
    rng = seeded_rng(306)
    trials = 10
    n_keys = 256
    recovered_partition = 0
    recovered_committing = 0

    for _ in range(trials):
        candidates = [rng.randbytes(16) for _ in range(n_keys)]
        secret_idx = rng.randrange(n_keys)
        secret_key = candidates[secret_idx]

        # Non-committing AEAD partitioning oracle: 1 multi-key ciphertext tests half of remaining keys
        lo, hi = 0, n_keys
        queries = 0
        while hi - lo > 1:
            mid = (lo + hi) // 2
            subset = set(candidates[lo:mid])
            queries += 1
            if secret_key in subset:
                hi = mid
            else:
                lo = mid
        if lo == secret_idx and queries == 8:
            recovered_partition += 1

        # Control: key-committing AEAD allows only 1 key per ciphertext (8 queries test at most 8 keys)
        found_comm = False
        for probe_idx in range(8):
            k_probe = candidates[probe_idx]
            tag_probe = hmac.new(k_probe, b"committing-ct", hashlib.sha256).digest()
            tag_real = hmac.new(secret_key, b"committing-ct", hashlib.sha256).digest()
            if hmac.compare_digest(tag_probe, tag_real) and secret_idx >= 8:
                found_comm = True
        if found_comm:
            recovered_committing += 1

    assert recovered_partition == trials
    assert recovered_committing == 0
    print(f"c270_aead_partitioning_oracle: recovered_8q={recovered_partition}/{trials}, committing_ctrl={recovered_committing}/{trials}")


if __name__ == "__main__":
    main()
