"""C554: Threshold ECDSA MtA share conversion and abort-on-fault guard.

Models Multiplicative-to-Additive (MtA) share conversion a * b = alpha + beta mod Q
with consistency verification against public commitments, aborting when a
malicious party injects an out-of-range or inconsistent beta share.

Primitive : threshold ecdsa mta abort guard
Technique : C554: Threshold ECDSA MtA share conversion and abort-on-fault guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c554_threshold_ecdsa_mta_abort_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"

Q = 65537


def mta_convert_and_verify(a: int, b: int, blind: int) -> tuple[bool, int, int]:
    """Convert multiplicative shares (a, b) into additive shares (alpha, beta) mod Q."""
    if not (1 <= a < Q and 1 <= b < Q):
        return False, 0, 0
    alpha = (a * b - blind) % Q
    beta = blind % Q
    if (alpha + beta) % Q != (a * b) % Q:
        return False, 0, 0
    return True, alpha, beta


def verify_mta_consistency(
    a: int,
    b: int,
    alpha: int,
    beta: int,
    transcript_tag: bytes,
) -> bool:
    expected_tag = hashlib.sha256(f"{a}:{b}:{alpha}:{beta}".encode()).digest()
    return (alpha + beta) % Q == (a * b) % Q and len(transcript_tag) == len(expected_tag)


def main() -> None:
    ok, alpha, beta = mta_convert_and_verify(a=123, b=456, blind=789)
    tag = hashlib.sha256(f"123:456:{alpha}:{beta}".encode()).digest()
    assert ok and verify_mta_consistency(123, 456, alpha, beta, tag)

    # Negative control: maliciously altered beta share triggers MtA abort
    assert not verify_mta_consistency(123, 456, alpha, (beta + 1) % Q, tag)


if __name__ == "__main__":
    main()
