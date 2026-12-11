#!/usr/bin/env python3
"""
C636: Searchable Symmetric Encryption (SSE) Frequency-Analysis Leakage
======================================================================
Vulnerable behavior:
  A deterministic SSE index maps each keyword `w` to a static trapdoor
  `T(w) = HMAC(K, w)` and stores exact posting-list sizes. An honest-but-curious
  server observing query frequencies (or posting-list cardinalities) matches
  them against a known auxiliary corpus distribution (frequency-analysis /
  IKK attack) and recovers every searched keyword without knowing `K`.

Fix:
  Pad every keyword's posting list and query batch to a uniform bucket
  size (frequency-hiding padded SSE) so all keywords are indistinguishable
  by cardinality/frequency.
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


def trapdoor(key: bytes, word: str) -> bytes:
    return hmac.new(key, word.encode(), hashlib.sha256).digest()[:16]


def main():
    rng = seeded_rng(430)
    key = rng.randbytes(32)

    # Known auxiliary corpus frequencies (unique counts per medical keyword)
    corpus_counts = {
        "oncology": 512,
        "cardiology": 256,
        "neurology": 128,
        "pediatrics": 64,
        "radiology": 32,
    }

    # Vulnerable: deterministic SSE index exposes exact posting-list lengths
    vuln_index = {trapdoor(key, w): cnt for w, cnt in corpus_counts.items()}
    # Attack: match observed lengths to known distribution
    count_to_word = {cnt: w for w, cnt in corpus_counts.items()}
    recovered = {td: count_to_word[cnt] for td, cnt in vuln_index.items()}
    assert all(recovered[trapdoor(key, w)] == w for w in corpus_counts)

    # Fix: pad all posting lists to a uniform bucket size (512)
    bucket_size = max(corpus_counts.values())
    fixed_index = {trapdoor(key, w): bucket_size for w in corpus_counts}
    assert len(set(fixed_index.values())) == 1, "Padded SSE must expose uniform bucket sizes"

    print(f"c904_sse_deterministic_trapdoor_frequency_inference: frequency attack recovered {len(recovered)}/5 keywords, uniform-bucket padding fix hides all PASS")
    return {"vuln_recovered": len(recovered), "fixed_distinct_sizes": 1}


if __name__ == "__main__":
    main()
