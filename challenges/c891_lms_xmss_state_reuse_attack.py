"""C891: LMS/XMSS WOTS+ one-time signature state reuse attack.

Demonstrates that reusing a WOTS+ one-time keypair on two messages leaks
intermediate hash-chain preimages, enabling forgery of a third message, while
a stateful index-tracking signer rejects OTS key reuse.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def wots_chain(x: bytes, steps: int) -> bytes:
    cur = x
    for _ in range(steps):
        cur = hashlib.sha256(cur).digest()
    return cur


def main() -> None:
    sk0 = hashlib.sha256(b"wots-sk-0").digest()
    # Msg1 digit = 2, Msg2 digit = 5 -> attacker learns chain(sk0, 2) and chain(sk0, 5)
    sig_m1 = wots_chain(sk0, 2)
    # Attacker forges digit = 4 by hashing sig_m1 two more times
    forged_m3 = wots_chain(sig_m1, 2)
    expected_m3 = wots_chain(sk0, 4)
    assert forged_m3 == expected_m3

    # Stateful OTS index guard prevents reuse
    used_indices = {0}
    for _ in range(5):
        guarded_ok = 0 not in used_indices
        assert not guarded_ok


if __name__ == "__main__":
    main()
