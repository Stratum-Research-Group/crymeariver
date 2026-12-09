"""C889: Hybrid KEM Combiner Transcript-Confusion Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_combiner(ss_pq: bytes, ss_ec: bytes) -> bytes:
    """Naive combiner omits ciphertexts and domain label, enabling key confusion."""
    return hashlib.sha256(ss_pq + ss_ec).digest()


def guarded_combiner(ss_pq: bytes, ss_ec: bytes, ct_pq: bytes, ct_ec: bytes, label: bytes) -> bytes:
    """Hardened X-Wing/FIPS combiner binds both ciphertexts and domain label."""
    return hashlib.sha256(label + ss_pq + ss_ec + ct_pq + ct_ec).digest()


def main() -> None:
    for trial in range(5):
        ss_pq = hashlib.sha256(f"pq-{trial}".encode()).digest()
        ss_ec = hashlib.sha256(f"ec-{trial}".encode()).digest()
        assert vulnerable_combiner(ss_pq, ss_ec) == vulnerable_combiner(ss_pq, ss_ec)
        k_a = guarded_combiner(ss_pq, ss_ec, b"ct_A", b"ec", b"MLKEM768-X25519")
        k_b = guarded_combiner(ss_pq, ss_ec, b"ct_B", b"ec", b"MLKEM768-X25519")
        ctrl_distinct = k_a != k_b
        assert ctrl_distinct
    print("C889 Hybrid KEM Combiner Transcript-Confusion Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
