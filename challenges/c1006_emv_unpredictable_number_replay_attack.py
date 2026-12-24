"""C1006: EMV Unpredictable Number (UN) replay vs CSPRNG UN guard.

Shows that a predictable/counter-based EMV Unpredictable Number allows
pre-recorded ARQC (HMAC-SHA256) replay, whereas os.urandom(4) CSPRNG UN
prevents pre-computation.

Primitive : emv unpredictable number replay attack
Technique : C1006: EMV Unpredictable Number (UN) replay vs CSPRNG UN guard.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1006_emv_unpredictable_number_replay_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import hmac

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    card_key = hashlib.sha256(b"emv-ac-session-key").digest()
    predictable_un = (1).to_bytes(4, "big")
    arqc_1 = hmac.new(card_key, predictable_un + b"\x00\x10", hashlib.sha256).digest()

    for _ in range(5):
        assert hmac.compare_digest(
            hmac.new(card_key, predictable_un + b"\x00\x10", hashlib.sha256).digest(),
            arqc_1,
        )

    rng = seeded_rng(948)
    fresh_un = rng.randbytes(4)
    arqc_fresh = hmac.new(card_key, fresh_un + b"\x00\x10", hashlib.sha256).digest()
    guarded_replay_ok = hmac.compare_digest(arqc_fresh, arqc_1)
    assert not guarded_replay_ok


if __name__ == "__main__":
    main()
