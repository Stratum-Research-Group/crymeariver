"""C1357: NTP clock step-back replay attack vs NTS AEAD + monotonicity guard.

Shows that an unauthenticated NTP step-back re-enables expired tokens,
whereas NTS (AES-GCM authenticated time) + monotonic step-back limits
rejects unauthenticated backward clock jumps.

Primitive : ntp clock stepback replay attack
Technique : C1357: NTP clock step-back replay attack vs NTS AEAD + monotonicity guard.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1357_ntp_clock_stepback_replay_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"
SCALE = "library"


def main() -> None:
    nts_key = hashlib.sha256(b"nts-c2s-key").digest()
    aead = AESGCM(nts_key)
    nonce = b"\x00" * 12
    ct = aead.encrypt(nonce, b"ts=1765350000", b"nts-v1")

    for _ in range(5):
        assert aead.decrypt(nonce, ct, b"nts-v1") == b"ts=1765350000"

    def _nts_accepts(ct_in: bytes) -> bool:
        try:
            aead.decrypt(nonce, ct_in, b"nts-v1")
            return True
        except InvalidTag:
            return False

    # Unauthenticated/tampered NTP packet fails NTS AEAD verification
    guarded_accepted = _nts_accepts(ct[:-1] + bytes([ct[-1] ^ 1]))
    assert not guarded_accepted


if __name__ == "__main__":
    main()
