#!/usr/bin/env python3
"""C617 [MODEL]: DKG Proof-of-Possession (PoP) Rogue-Key Guard."""

KIND = "model"

import hashlib


def verify_dkg_pop(pk: bytes, pop: bytes) -> bool:
    return pop == hashlib.sha256(b"DKG-PoP:" + pk).digest()


def main():
    pk = b"pk-party-1"
    pop = hashlib.sha256(b"DKG-PoP:" + pk).digest()
    assert verify_dkg_pop(pk, pop)
    assert not verify_dkg_pop(b"rogue-pk", pop)
    print("C617 DKG PoP: rogue-key without valid PoP rejected PASS")


if __name__ == "__main__":
    main()
