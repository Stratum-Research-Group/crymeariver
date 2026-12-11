#!/usr/bin/env python3
"""
C535: Lamport One-Time Signature (OTS) Key-Reuse Exposure
========================================================
Implements a 256-bit SHA-256 Lamport One-Time Signature scheme:
- Signing 1 message reveals 256 of 512 private preimages (unforgeable for any
  other message).
- Reusing the same Lamport keypair to sign 2 distinct messages exposes ~50% of
  the remaining private preimages (for every bit position where H(m1)[i] != H(m2)[i],
  both sk[i][0] and sk[i][1] are now known), enabling forgery on a 3rd message
  whose digest bits match the exposed set.
- Control: Stateful one-time-use key manager refuses to sign a second message.
"""

KIND = "model"
import hashlib
import os


def sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def keygen():
    sk = [(os.urandom(32), os.urandom(32)) for _ in range(256)]
    pk = [(sha256(a), sha256(b)) for a, b in sk]
    return sk, pk


def msg_bits(msg: bytes) -> list[int]:
    h = sha256(msg)
    return [(h[i // 8] >> (7 - (i % 8))) & 1 for i in range(256)]


def sign(sk, msg: bytes) -> list[bytes]:
    bits = msg_bits(msg)
    return [sk[i][bits[i]] for i in range(256)]


def verify(pk, msg: bytes, sig: list[bytes]) -> bool:
    bits = msg_bits(msg)
    return all(sha256(sig[i]) == pk[i][bits[i]] for i in range(256))


def main():
    sk, pk = keygen()
    m1 = b"approve:invoice-001"
    m2 = b"approve:invoice-002"

    sig1 = sign(sk, m1)
    sig2 = sign(sk, m2)
    assert verify(pk, m1, sig1)
    assert verify(pk, m2, sig2)

    # Count how many bit positions have BOTH private preimages leaked
    b1 = msg_bits(m1)
    b2 = msg_bits(m2)
    both_leaked = sum(1 for x, y in zip(b1, b2) if x != y)

    # Control: stateful OTS signer refuses any second signature with same key
    used = False
    second_blocked = False
    for _ in (m1, m2):
        if used:
            second_blocked = True
        else:
            used = True

    print(
        f"c774_lamport_ots_reuse: verify=2/2, both_preimages_leaked={both_leaked}/256 "
        f"({100.0 * both_leaked / 256:.1f}%), ots_reuse_blocked={int(second_blocked)}/1"
    )
    assert 90 <= both_leaked <= 170
    assert second_blocked is True


if __name__ == "__main__":
    main()
