#!/usr/bin/env python3
"""
C540: XMSS / LMS Stateful Hash-Based Signature Index-Reuse WOTS+ Forgery
========================================================================
Demonstrates why stateful hash-based signatures (XMSS / LMS) suffer catastrophic
forgery if VM snapshot rollback causes a single WOTS+ leaf index to be reused:
- Signing two messages `m1, m2` with the same WOTS+ key reveals hash-chain
  entries at positions `d1[i]` and `d2[i]`. For any target message `m3` whose
  digits satisfy `d3[i] >= min(d1[i], d2[i])` for all `i`, an attacker advances
  the leaked chain entries forward without knowing the secret seed and forges a
  valid WOTS+ signature (`10/10` forged).
- Control: Strictly monotonic non-volatile index counter (never reusing a leaf
  index) blocks WOTS+ chain-combination forgery (`0/10`).
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

W = 16  # Winternitz base w = 16 (4-bit digits)
CHAINS = 8


def chain_hash(val: bytes, steps: int) -> bytes:
    cur = val
    for _ in range(steps):
        cur = hashlib.sha256(cur).digest()[:16]
    return cur


def wots_sign(sk: list[bytes], digits: list[int]) -> list[bytes]:
    return [chain_hash(sk[i], digits[i]) for i in range(CHAINS)]


def wots_verify(pk: list[bytes], digits: list[int], sig: list[bytes]) -> bool:
    return all(chain_hash(sig[i], (W - 1) - digits[i]) == pk[i] for i in range(CHAINS))


def main():
    rng = seeded_rng(314)
    trials = 10
    forged_reused = 0
    monotonic_ctrl = 0

    for _ in range(trials):
        sk = [rng.randbytes(16) for _ in range(CHAINS)]
        pk = [chain_hash(s, W - 1) for s in sk]

        # Reused WOTS+ index signs two messages m1, m2 (digits d1, d2)
        d1 = [rng.randrange(0, 6) for _ in range(CHAINS)]
        d2 = [rng.randrange(0, 6) for _ in range(CHAINS)]
        sig1 = wots_sign(sk, d1)
        sig2 = wots_sign(sk, d2)

        # Target message m3 has digits >= min(d1[i], d2[i]) -> attacker forges sig3!
        d3 = [min(d1[i], d2[i]) + rng.randrange(1, 8) for i in range(CHAINS)]
        sig3_forged = []
        for i in range(CHAINS):
            if d1[i] <= d2[i]:
                sig3_forged.append(chain_hash(sig1[i], d3[i] - d1[i]))
            else:
                sig3_forged.append(chain_hash(sig2[i], d3[i] - d2[i]))
        if wots_verify(pk, d3, sig3_forged):
            forged_reused += 1

        # Control: monotonic counter uses a brand-new independent WOTS+ keypair pk_next
        sk_next = [rng.randbytes(16) for _ in range(CHAINS)]
        pk_next = [chain_hash(s, W - 1) for s in sk_next]
        if wots_verify(pk_next, d3, sig3_forged):
            monotonic_ctrl += 1

    assert forged_reused == trials
    assert monotonic_ctrl == 0
    print(f"c779_xmss_stateful_index_reuse: forged={forged_reused}/{trials}, monotonic_idx_ctrl={monotonic_ctrl}/{trials}")


if __name__ == "__main__":
    main()
