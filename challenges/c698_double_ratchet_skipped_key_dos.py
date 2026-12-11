#!/usr/bin/env python3
"""
C698: Signal Double Ratchet Skipped-Message-Key DoS
===================================================
Vulnerable behavior:
  In the Signal Double Ratchet, out-of-order messages carry a header
  counter `N`. A naive receiver advances its symmetric chain `N - Nr`
  times and caches every skipped message key BEFORE authenticating the
  message. An attacker sending a single forged header with `N = 50,000`
  (or `10,000,000`) forces unbounded KDF work and memory allocation.

Fix:
  Enforce a strict `MAX_SKIP` ceiling (e.g., `MAX_SKIP = 1000`) and
  reject any header with `N - Nr > MAX_SKIP` before deriving any keys.
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def kdf_ck(ck: bytes) -> tuple[bytes, bytes]:
    mk = hashlib.sha256(b"DR-MK|" + ck).digest()
    next_ck = hashlib.sha256(b"DR-CK|" + ck).digest()
    return next_ck, mk


def skip_keys_vulnerable(ck: bytes, nr: int, header_n: int) -> int:
    steps = 0
    while nr < header_n:
        ck, _mk = kdf_ck(ck)
        nr += 1
        steps += 1
    return steps


def skip_keys_fixed(ck: bytes, nr: int, header_n: int, max_skip: int = 1000) -> int:
    if header_n < nr or (header_n - nr) > max_skip:
        raise ValueError(f"Header counter jump {header_n - nr} exceeds MAX_SKIP={max_skip}")
    return skip_keys_vulnerable(ck, nr, header_n)


def main():
    rng = seeded_rng(449)
    ck = rng.randbytes(32)

    # Vulnerable: forged header N=5000 forces 5000 KDF derivations
    steps_vuln = skip_keys_vulnerable(ck, nr=0, header_n=5000)
    assert steps_vuln == 5000

    # Fixed: MAX_SKIP=1000 rejects N=5000 with 0 KDF derivations
    rejected = False
    try:
        skip_keys_fixed(ck, nr=0, header_n=5000, max_skip=1000)
    except ValueError:
        rejected = True
    assert rejected

    # Legitimate small out-of-order jump succeeds
    assert skip_keys_fixed(ck, nr=0, header_n=5, max_skip=1000) == 5

    print("c698_double_ratchet_skipped_key_dos: forged header forced 5000 KDF steps, jump-limit=1000 fix rejects with 0 steps PASS")
    return {"vuln_steps": steps_vuln, "fixed_rejected": True}


if __name__ == "__main__":
    main()
