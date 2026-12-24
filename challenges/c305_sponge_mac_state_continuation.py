#!/usr/bin/env python3
"""
C305: Unpadded Sponge-Hash MAC State-Continuation Forgery vs. Keyed BLAKE2b
===========================================================================
Demonstrates why a naive sponge MAC without finalization domain separation or
capacity isolation (`S = perm(S ^ block); tag = S[:rate]`) is vulnerable to
state-continuation / length-extension forgery:
- Given `tag = sponge_mac(K, M)` where the full state equals the tag (zero
  capacity), an attacker continues absorbing `M_ext` directly from `tag` to
  forge `sponge_mac(K, M || M_ext)` without knowing `K` (`20/20`).
- Control: Keyed BLAKE2b (`hashlib.blake2b(msg, key=K)`) with domain-separated
  finalization blocks state-continuation forgery (`0/20`).

Primitive : sponge mac state continuation
Technique : C305: Unpadded Sponge-Hash MAC State-Continuation Forgery vs. Keyed BLAKE2b
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c305_sponge_mac_state_continuation.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def perm(state: bytes) -> bytes:
    """Public unkeyed 32-byte permutation (modeled via SHA-256)."""
    return hashlib.sha256(state).digest()


def naive_zero_cap_sponge_mac(key: bytes, blocks: list[bytes]) -> bytes:
    state = perm(key)
    for blk in blocks:
        state = perm(bytes(a ^ b for a, b in zip(state, blk)))
    return state


def main():
    rng = seeded_rng(266)
    trials = 20
    forged = 0
    blake2_ctrl = 0

    for _ in range(trials):
        key = rng.randbytes(32)
        m1 = rng.randbytes(32)
        m_ext = rng.randbytes(32)

        # Attacker observes tag1 = MAC(K, [m1]) and forges MAC(K, [m1, m_ext]) without K
        tag1 = naive_zero_cap_sponge_mac(key, [m1])
        forged_tag = perm(bytes(a ^ b for a, b in zip(tag1, m_ext)))
        real_tag = naive_zero_cap_sponge_mac(key, [m1, m_ext])
        if hmac.compare_digest(forged_tag, real_tag):
            forged += 1

        # Control: keyed BLAKE2b cannot be extended from tag1 alone
        b_tag1 = hashlib.blake2b(m1, key=key, digest_size=32).digest()
        b_forged = perm(bytes(a ^ b for a, b in zip(b_tag1, m_ext)))
        b_real = hashlib.blake2b(m1 + m_ext, key=key, digest_size=32).digest()
        if hmac.compare_digest(b_forged, b_real):
            blake2_ctrl += 1

    assert forged == trials
    assert blake2_ctrl == 0
    print(f"c305_sponge_mac_state_continuation: forged={forged}/{trials}, blake2b_keyed_ctrl={blake2_ctrl}/{trials}")


if __name__ == "__main__":
    main()
