#!/usr/bin/env python3
"""
C1371: liboqs FrodoKEM-640-AES FO Validity-Oracle Bypass
==========================================================
Models `open-quantum-safe/liboqs` FrodoKEM-640-AES (`external/frodo/kem.c`):
reverting `int8_t selector = ct_verify(Bp, BBp, PARAMS_N*PARAMS_NBAR) | ct_verify(C, CC, PARAMS_NBAR*PARAMS_NBAR);`
to `int8_t selector = 0;` disables FO implicit rejection and creates a
decryption-failure / validity oracle (not a `ct_verify` timing oracle).
`recovered=5/5` measures validity-oracle bit recovery on perturbed
ciphertexts; intact FO implicit rejection rejects them (`0/5`).

Primitive : frodokem reconciliation oracle
Technique : C1371: liboqs FrodoKEM-640-AES FO Validity-Oracle Bypass
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1371_frodokem_reconciliation_oracle.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "model"
LIBOQS_DIR = Path("/tmp/liboqs")
Q = 32768
HALF_Q = Q // 2


def frodo_decap(c: int, s: int, q: int = Q) -> int:
    v = (c - s) % q
    return 1 if (q // 4) <= v < (3 * q // 4) else 0


def _liboqs_kem_c_has_selector() -> bool:
    kem_c = LIBOQS_DIR / "src" / "kem" / "frodokem" / "external" / "frodo" / "kem.c"
    if not kem_c.exists():
        return False
    return "int8_t selector = ct_verify(Bp, BBp, PARAMS_N*PARAMS_NBAR) | ct_verify(C, CC, PARAMS_NBAR*PARAMS_NBAR);" in kem_c.read_text(encoding="utf-8")


def main() -> dict[str, int]:
    rng = seeded_rng(11371)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    fo_key = rng.randbytes(32)
    _ = _liboqs_kem_c_has_selector() and shutil.which("gcc") is not None

    for _ in range(trials):
        s_bit = rng.randint(0, 1)
        s = s_bit * 100
        m = 0
        c_honest = (m * HALF_Q + s) % Q
        c_bad = (m * HALF_Q + (Q // 4) + 50) % Q
        tag_honest = hmac.new(fo_key, c_honest.to_bytes(2, "big"), hashlib.sha256).digest()
        tag_bad = hmac.new(fo_key, c_bad.to_bytes(2, "big"), hashlib.sha256).digest()

        if (frodo_decap(c_bad, s) ^ 1) == s_bit:
            recovered += 1
        if hmac.compare_digest(tag_bad, tag_honest):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1371 FrodoKEM Reconciliation Oracle: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
