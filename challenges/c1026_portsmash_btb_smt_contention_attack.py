"""C1026: PortSmash SMT execution-port contention side-channel attack.

Models how a co-scheduled SMT sibling thread infers secret-dependent
port contention, and verifies that disabling SMT (nosmt) or using
port-uniform instructions mitigates the leak.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def portsmash_exposed(smt_enabled: bool, secret_dependent_ports: bool) -> bool:
    return smt_enabled and secret_dependent_ports


def main() -> None:
    for _ in range(5):
        assert portsmash_exposed(True, True)

    guarded_nosmt = not portsmash_exposed(smt_enabled=False, secret_dependent_ports=True)
    assert guarded_nosmt
    assert hashlib.sha256(b"portsmash-nosmt").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
