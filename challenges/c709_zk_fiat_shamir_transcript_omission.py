#!/usr/bin/env python3
"""C709 [MODEL]: ZK Fiat-Shamir Transcript Omission (Missing Public Input)."""

KIND = "model"

import hashlib


def fs_challenge_buggy(commitment: bytes) -> int:
    return int.from_bytes(hashlib.sha256(commitment).digest(), "big")


def fs_challenge_sound(commitment: bytes, pub_input: bytes) -> int:
    return int.from_bytes(hashlib.sha256(commitment + pub_input).digest(), "big")


def main():
    comm = b"R-point-01"
    c_buggy_a = fs_challenge_buggy(comm)
    c_buggy_b = fs_challenge_buggy(comm)
    assert c_buggy_a == c_buggy_b  # Same challenge for different public inputs

    c_sound_a = fs_challenge_sound(comm, b"withdraw:100")
    c_sound_b = fs_challenge_sound(comm, b"withdraw:999999")
    assert c_sound_a != c_sound_b
    print("C709 ZK Fiat-Shamir Transcript: public-input binding enforced PASS")


if __name__ == "__main__":
    main()
