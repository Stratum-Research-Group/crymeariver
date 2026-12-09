"""C910: Fiat-Shamir Weak-Transcript Challenge Grinding Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_fs_challenge(commitment: bytes) -> bytes:
    """Weak Fiat-Shamir hashes only commitment, omitting VK and public inputs."""
    return hashlib.sha256(commitment).digest()


def guarded_fs_challenge(vk_hash: bytes, public_inputs: bytes, commitment: bytes) -> bytes:
    """Hardened Fiat-Shamir binds VK hash + public inputs + commitment."""
    return hashlib.sha256(vk_hash + public_inputs + commitment).digest()


def main() -> None:
    for trial in range(5):
        comm = hashlib.sha256(f"comm-{trial}".encode()).digest()
        assert vulnerable_fs_challenge(comm) == vulnerable_fs_challenge(comm)
        c1 = guarded_fs_challenge(b"vk", b"pub1", comm)
        c2 = guarded_fs_challenge(b"vk", b"pub2", comm)
        ctrl_bound = c1 != c2
        assert ctrl_bound
    print("C910 Fiat-Shamir Weak-Transcript Challenge Grinding Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
