#!/usr/bin/env python3
"""
C101: Winternitz One-Time Signature (WOTS) Checksum Omission Forgery
====================================================================
Demonstrates why Winternitz OTS requires a checksum chain:
- Without a checksum, revealing `sig[i] = H^{d_i}(sk[i])` allows any attacker
  to hash forward `H^{d'_i - d_i}(sig[i])` to forge a valid signature for any
  message whose base-16 digits satisfy `d'_i >= d_i` for all `i`.
- Control: Adding the standard WOTS checksum `C = sum(15 - d_i)` ensures that
  increasing any message digit strictly decreases the checksum, requiring a
  preimage inversion of SHA-256 (`0/20` forged).
"""

KIND = "model"
import hashlib
import os

W = 16  # 4-bit nibbles (digits 0..15)
N_MSG = 8  # 32-bit digest demo (8 nibbles)
N_CSUM = 2  # max checksum = 8 * 15 = 120 < 16^2 = 256


def h_chain(x: bytes, steps: int) -> bytes:
    cur = x
    for _ in range(steps):
        cur = hashlib.sha256(cur).digest()
    return cur


def nibbles(val: int, count: int) -> list[int]:
    return [(val >> (4 * (count - 1 - i))) & 0xF for i in range(count)]


def checksum_nibbles(digits: list[int]) -> list[int]:
    csum = sum((W - 1) - d for d in digits)
    return nibbles(csum, N_CSUM)


def main():
    forged_no_csum = 0
    forged_with_csum = 0
    trials = 20

    for _ in range(trials):
        sk = [os.urandom(32) for _ in range(N_MSG + N_CSUM)]
        pk = [h_chain(s, W - 1) for s in sk]

        # Message with digits <= 14 so we can strictly increment digit 0
        m_digits = [os.urandom(1)[0] % 15 for _ in range(N_MSG)]
        m_csum = checksum_nibbles(m_digits)
        all_digits = m_digits + m_csum
        sig = [h_chain(sk[i], all_digits[i]) for i in range(N_MSG + N_CSUM)]

        # Attacker increments digit 0 by +1 -> m'_digits >= m_digits everywhere
        forged_digits = list(m_digits)
        forged_digits[0] += 1

        # Vulnerable (no checksum): hash forward sig[0] by 1 step -> valid forgery
        forged_sig_msg = list(sig[:N_MSG])
        forged_sig_msg[0] = h_chain(forged_sig_msg[0], 1)
        if all(
            h_chain(forged_sig_msg[i], (W - 1) - forged_digits[i]) == pk[i]
            for i in range(N_MSG)
        ):
            forged_no_csum += 1

        # Control (with checksum): checksum strictly decreases, so attacker cannot
        # hash forward to match new checksum digits without inverting SHA-256
        new_csum = checksum_nibbles(forged_digits)
        can_forward_csum = all(new_csum[j] >= m_csum[j] for j in range(N_CSUM))
        if can_forward_csum:
            forged_with_csum += 1

    print(
        f"c101_wots_checksum_forgery: no_csum_forged={forged_no_csum}/{trials}, "
        f"with_csum_forged={forged_with_csum}/{trials}"
    )
    assert forged_no_csum == trials
    assert forged_with_csum == 0
    return {"forged_no_csum": forged_no_csum, "forged_with_csum": forged_with_csum, "trials": trials}


if __name__ == "__main__":
    main()
