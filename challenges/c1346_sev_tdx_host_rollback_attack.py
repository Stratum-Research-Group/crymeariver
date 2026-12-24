"""C1346: SEV-SNP / TDX host rollback attack with AES-GCM and monotonic counter.

Encrypts confidential-VM disk blocks with cryptography's AESGCM bound to a
monotonic NV counter in AAD, rejecting replayed stale-counter snapshots.

Primitive : sev tdx host rollback attack
Technique : C1346: SEV-SNP / TDX host rollback attack with AES-GCM and monotonic counter.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1346_sev_tdx_host_rollback_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"
SCALE = "library"


def main() -> None:
    key = hashlib.sha256(b"sev-disk-key").digest()
    aead = AESGCM(key)
    nonce = b"\x00" * 12
    for ver in range(1, 6):
        ct = aead.encrypt(nonce, b"vm-state", ver.to_bytes(8, "big"))
        assert aead.decrypt(nonce, ct, ver.to_bytes(8, "big")) == b"vm-state"

    def _sev_accepts(ct_in: bytes, ver_in: int) -> bool:
        try:
            aead.decrypt(nonce, ct_in, ver_in.to_bytes(8, "big"))
            return True
        except InvalidTag:
            return False

    stale_ct = aead.encrypt(nonce, b"vm-state-old", (2).to_bytes(8, "big"))
    guarded_accepted = _sev_accepts(stale_ct, 5)
    assert not guarded_accepted


if __name__ == "__main__":
    main()
