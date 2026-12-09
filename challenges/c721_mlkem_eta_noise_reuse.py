#!/usr/bin/env python3
"""C721 [MODEL]: ML-KEM Noise-Seed Reuse Detection."""

KIND = "model"


def derive_noise_poly(seed: bytes, nonce: int) -> tuple[bytes, int]:
    return (seed, nonce)


def main():
    seen: set[tuple[bytes, int]] = set()
    s = b"\x33" * 32
    for n in range(4):
        tag = derive_noise_poly(s, n)
        assert tag not in seen
        seen.add(tag)
    assert derive_noise_poly(s, 0) in seen  # Reused nonce detected
    assert derive_noise_poly(s, 99) not in seen  # Fresh nonce not seen
    print("C721 ML-KEM Noise Reuse: distinct PRF domain-separation nonces PASS")


if __name__ == "__main__":
    main()
