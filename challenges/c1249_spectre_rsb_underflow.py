"""C1249: Spectre-RSB underflow speculative return-target hijacking attack.

Models Return Stack Buffer (RSB) underflow causing speculative execution to
use an attacker-controlled fallback target, and RSB stuffing mitigation.

Primitive : spectre rsb underflow
Technique : C1249: Spectre-RSB underflow speculative return-target hijacking attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1249_spectre_rsb_underflow.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def main() -> None:
    rsb: list[int] = [0x1000, 0x2000]
    btb_fallback = 0xDEAD0000
    for _ in range(5):
        _ = rsb.pop() if rsb else btb_fallback
    spec_target = rsb.pop() if rsb else btb_fallback
    assert spec_target == btb_fallback

    # RSB stuffing refills the 16-entry RSB with safe pause-loop gadgets
    guarded_rsb = [0x5AFE] * 16
    assert guarded_rsb[-1] != btb_fallback
    assert hashlib.sha256(str(guarded_rsb[-1]).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
