"""C1036: SEV-SNP / TDX host rollback attack with AES-GCM and monotonic counter.

Encrypts confidential-VM disk blocks with cryptography's AESGCM bound to a
monotonic NV counter in AAD, rejecting replayed stale-counter snapshots.
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"


def main() -> None:
    key = hashlib.sha256(b"sev-disk-key").digest()
    aead = AESGCM(key)
    nonce = b"\x00" * 12
    for ver in range(1, 6):
        ct = aead.encrypt(nonce, b"vm-state", ver.to_bytes(8, "big"))
        assert aead.decrypt(nonce, ct, ver.to_bytes(8, "big")) == b"vm-state"

    stale_ct = aead.encrypt(nonce, b"vm-state-old", (2).to_bytes(8, "big"))
    guarded_accepted = True
    try:
        aead.decrypt(nonce, stale_ct, (5).to_bytes(8, "big"))
    except InvalidTag:
        guarded_accepted = False
    assert not guarded_accepted


if __name__ == "__main__":
    main()
