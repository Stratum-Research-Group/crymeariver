#!/usr/bin/env python3
"""
C212: WOTS+ Missing Checksum-Chain Verification — Forward-Hash Forgery
======================================================================
Demonstrates why Winternitz One-Time Signatures (WOTS+ in XMSS / FIPS 205)
MUST append checksum digits `csum = sum(w - 1 - d_i)`:
- Without checksum chains, given a valid signature on digits `d` where
  `d[0] < w - 1`, an attacker hashes `sig[0]` one more time to forge a valid
  signature on `d'` with `d'[0] = d[0] + 1` (`20/20` forged).
- Control: With WOTS+ checksum chains, incrementing `d[0]` *decrements* the
  checksum digit, requiring a hash preimage to forge (`0/20` forged).

Primitive : wots missing checksum forgery
Technique : C212: WOTS+ Missing Checksum-Chain Verification — Forward-Hash Forgery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c212_wots_missing_checksum_forgery.py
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

W = 16
MSG_CHAINS = 4


def chain_hash(val: bytes, steps: int) -> bytes:
    cur = val
    for _ in range(steps):
        cur = hashlib.sha256(cur).digest()[:16]
    return cur


def csum_digits(digits: list[int]) -> list[int]:
    c = sum((W - 1) - d for d in digits)
    return [(c >> 4) & 0xF, c & 0xF]


def main():
    rng = seeded_rng(394)
    trials = 20
    forged_no_csum = 0
    forged_with_csum = 0

    for _ in range(trials):
        total = MSG_CHAINS + 2
        sk = [rng.randbytes(16) for _ in range(total)]
        pk = [chain_hash(s, W - 1) for s in sk]

        d = [rng.randrange(0, W - 1) for _ in range(MSG_CHAINS)]
        full_d = d + csum_digits(d)
        sig = [chain_hash(sk[i], full_d[i]) for i in range(total)]

        # Forge d_evil by incrementing d[0] -> d[0] + 1 and hashing sig[0] once more
        d_evil = [d[0] + 1] + d[1:]
        sig_evil_msg = [chain_hash(sig[0], 1)] + sig[1:MSG_CHAINS]
        if all(chain_hash(sig_evil_msg[i], (W - 1) - d_evil[i]) == pk[i] for i in range(MSG_CHAINS)):
            forged_no_csum += 1

        # Control: with checksum chains, full_d_evil has strictly smaller checksum -> sig cannot be advanced!
        full_d_evil = d_evil + csum_digits(d_evil)
        sig_evil_full = sig_evil_msg + sig[MSG_CHAINS:]
        if all(chain_hash(sig_evil_full[i], (W - 1) - full_d_evil[i]) == pk[i] for i in range(total)):
            forged_with_csum += 1

    assert forged_no_csum == trials
    assert forged_with_csum == 0
    print(f"c212_wots_missing_checksum_forgery: forged_no_csum={forged_no_csum}/{trials}, csum_ctrl={forged_with_csum}/{trials}")


if __name__ == "__main__":
    main()
