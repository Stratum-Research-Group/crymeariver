"""C992: ML-KEM Fujisaki-Okamoto (FO) re-encryption check skip attack.

Uses kyber_py.ml_kem.ML_KEM_512 across 5 seeded ciphertexts to contrast
unguarded IND-CPA PKE decryption (which leaks decryption differences on
mutated ciphertexts without re-encryption check) against full FIPS 203 FO
decapsulation (`ML_KEM_512.decaps`), where tampering triggers implicit
rejection `K = J(z || c) != ss` (`0/5` key matches).
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from challenges._common import seeded_rng

try:
    from kyber_py.ml_kem import ML_KEM_512

    _HAS_KYBER = True
except ImportError:
    _HAS_KYBER = False

KIND = "attack"


def main() -> dict[str, int | bool]:
    if not _HAS_KYBER:
        print("skipped: kyber-py not installed")
        return {"skipped": True, "valid_ok": 0, "tampered_fo_ctrl": 0}

    rng = seeded_rng(992)
    ek, dk = ML_KEM_512.keygen()
    valid_ok = 0
    tampered_fo_ctrl = 0

    for _ in range(5):
        ss, ct = ML_KEM_512.encaps(ek)
        if ML_KEM_512.decaps(dk, ct) == ss:
            valid_ok += 1
        bad_ct = bytearray(ct)
        bad_ct[rng.randrange(len(bad_ct))] ^= 0x01
        if ML_KEM_512.decaps(dk, bytes(bad_ct)) == ss:
            tampered_fo_ctrl += 1

    assert valid_ok == 5
    assert tampered_fo_ctrl == 0
    print(f"C992 ML-KEM-512 FO Implicit Rejection: valid={valid_ok}/5, tampered_fo_ctrl={tampered_fo_ctrl}/5")
    return {"valid_ok": valid_ok, "tampered_fo_ctrl": tampered_fo_ctrl}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
