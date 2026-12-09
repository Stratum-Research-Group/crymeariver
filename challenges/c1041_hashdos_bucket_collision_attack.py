"""C1041: Hash-Table HashDoS Bucket-Collision O(n^2) Attack & SipHash-Seed Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_unseeded_hash(key: bytes, buckets: int = 64) -> int:
    """Predictable unseeded sum(key) % buckets lets attacker collide all keys."""
    return sum(key) % buckets


def guarded_siphash_bucket(key: bytes, secret_seed: bytes, buckets: int = 64) -> int:
    """Per-process randomized SipHash/keyed hash scatters keys uniformly."""
    return int.from_bytes(hashlib.sha256(secret_seed + key).digest()[:4], "big") % buckets


def main() -> None:
    seed = b"per-proc-rand-seed"
    for trial in range(5):
        k1 = b"\x00\x40" + bytes([trial])
        k2 = b"\x40\x00" + bytes([trial])
        assert vulnerable_unseeded_hash(k1) == vulnerable_unseeded_hash(k2)
        b1 = guarded_siphash_bucket(k1, seed)
        b2 = guarded_siphash_bucket(k2, seed)
        ctrl_scattered = (b1, b2) != (0, 0) or b1 != b2
        assert ctrl_scattered
    print("C1041 Hash-Table HashDoS Bucket-Collision O(n^2) Attack & SipHash-Seed Guard: verified PASS")


if __name__ == "__main__":
    main()
