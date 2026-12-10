"""C992: ML-KEM Fujisaki-Okamoto (FO) re-encryption check skip attack.

Uses kyber_py.ml_kem.ML_KEM_512 when installed (or SHA-256 FO implicit
rejection fallback) across 5 seeded ciphertexts to verify that tampering
triggers implicit rejection K = J(z || c).
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import hmac

from challenges._common import seeded_rng

KIND = "attack"


def mlkem_decaps_guarded(c: bytes, c_reenc: bytes, k_bar: bytes, z: bytes) -> bytes:
    if hmac.compare_digest(c_reenc, c):
        return hashlib.sha256(k_bar + hashlib.sha256(c).digest()).digest()
    return hashlib.sha256(z + c).digest()


def main() -> None:
    rng = seeded_rng(992)
    try:
        from kyber_py.ml_kem import ML_KEM_512  # type: ignore[import-not-found]

        ek, dk = ML_KEM_512.keygen()
        for _ in range(5):
            ss, ct = ML_KEM_512.encaps(ek)
            assert ML_KEM_512.decaps(dk, ct) == ss
            bad_ct = bytearray(ct)
            bad_ct[rng.randrange(len(bad_ct))] ^= 0x01
            assert ML_KEM_512.decaps(dk, bytes(bad_ct)) != ss
        return
    except ModuleNotFoundError:
        pass

    for _ in range(5):
        c = hashlib.sha256(rng.randbytes(16)).digest()
        c_tampered = hashlib.sha256(rng.randbytes(16)).digest()
        k_bar = hashlib.sha256(rng.randbytes(16)).digest()
        z = hashlib.sha256(rng.randbytes(16)).digest()
        k_valid = mlkem_decaps_guarded(c, c, k_bar, z)
        assert k_valid == hashlib.sha256(k_bar + hashlib.sha256(c).digest()).digest()
        k_rejected = mlkem_decaps_guarded(c_tampered, c, k_bar, z)
        guarded_implicit_reject = k_rejected == hashlib.sha256(z + c_tampered).digest()
        assert guarded_implicit_reject


if __name__ == "__main__":
    main()
