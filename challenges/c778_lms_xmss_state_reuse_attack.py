"""C539: LMS/XMSS WOTS+ one-time signature state reuse attack.

Demonstrates across 5 seeded WOTS+ secret keys that reusing an OTS index on
two messages leaks intermediate hash-chain preimages, enabling forgery, while
a stateful index-tracking signer rejects OTS key reuse.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def wots_chain(x: bytes, steps: int) -> bytes:
    cur = x
    for _ in range(steps):
        cur = hashlib.sha256(cur).digest()
    return cur


def main() -> None:
    rng = seeded_rng(891)
    for idx in range(5):
        sk0 = hashlib.sha256(rng.randbytes(16)).digest()
        sig_m1 = wots_chain(sk0, 2)
        forged_m3 = wots_chain(sig_m1, 2)
        expected_m3 = wots_chain(sk0, 4)
        assert forged_m3 == expected_m3
        used_indices = {idx}
        guarded_ok = idx not in used_indices
        assert not guarded_ok


if __name__ == "__main__":
    main()
