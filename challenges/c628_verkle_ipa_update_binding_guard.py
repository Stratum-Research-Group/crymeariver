#!/usr/bin/env python3
"""
C446 [MODEL]: Verkle-Tree IPA Commitment-Update Binding Guard.
Verifies that updating a leaf value delta_v updates the node commitment by
delta_v * G_i mod P.
"""

KIND = "model"
P = 340282366920938463463374607431768223907
G = 4


def verify_verkle_update(c_old: int, c_new: int, delta_v: int) -> bool:
    return (c_old * pow(G, delta_v, P)) % P == c_new % P


def main() -> None:
    c_old = pow(G, 100, P)
    c_new = pow(G, 125, P)
    assert verify_verkle_update(c_old, c_new, delta_v=25)
    assert not verify_verkle_update(c_old, c_new, delta_v=26)
    print("C446 Verkle-Tree IPA Commitment-Update Guard: verified PASS")


if __name__ == "__main__":
    main()
