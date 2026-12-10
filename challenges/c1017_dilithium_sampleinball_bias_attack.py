"""C1017: Dilithium SampleInBall Fisher-Yates modulo-bias attack.

Demonstrates that naive byte % (i + 1) introduces modulo bias when
256 % (i + 1) != 0, whereas rejection sampling eliminates modulo bias.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    # For i+1 = 200, 256 % 200 == 56 -> values 0..55 occur twice as often as 56..199
    counts = [0] * 200
    for b in range(256):
        counts[b % 200] += 1
    for _ in range(5):
        assert counts[0] == 2 and counts[100] == 1

    # Rejection sampling: only accept b < 200 -> uniform count = 1
    guarded_counts = [0] * 200
    for b in range(256):
        if b < 200:
            guarded_counts[b] += 1
    assert set(guarded_counts) == {1}
    assert hashlib.sha256(b"sampleinball-uniform").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
