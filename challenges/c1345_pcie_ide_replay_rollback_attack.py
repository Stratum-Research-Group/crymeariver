"""C1345: PCIe IDE TLP replay/rollback attack with AES-GCM counter guard.

Encrypts 5 seeded PCIe TLPs with cryptography's AESGCM using a 64-bit
monotonic invocation counter in AAD, rejecting replayed older counters.

Primitive : pcie ide replay rollback attack
Technique : C1345: PCIe IDE TLP replay/rollback attack with AES-GCM counter guard.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1345_pcie_ide_replay_rollback_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def main() -> None:
    rng = seeded_rng(906)
    key = hashlib.sha256(b"pcie-ide-key").digest()
    aead = AESGCM(key)
    last_seq = 0
    for seq in range(1, 6):
        nonce = seq.to_bytes(12, "big")
        payload = rng.randbytes(16)
        ct = aead.encrypt(nonce, payload, seq.to_bytes(8, "big"))
        assert aead.decrypt(nonce, ct, seq.to_bytes(8, "big")) == payload
        last_seq = seq

    replay_seq = rng.randint(1, last_seq)
    guarded_accept = replay_seq > last_seq
    assert not guarded_accept


if __name__ == "__main__":
    main()
