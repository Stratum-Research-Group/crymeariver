#!/usr/bin/env python3
"""
C247: ML-KEM Fujisaki-Okamoto Implicit vs. Explicit Rejection CCA Oracle
========================================================================
Demonstrates why FIPS 203 (ML-KEM) uses Fujisaki-Okamoto implicit rejection:
- Explicit-rejection KEM returns `None` / error on invalid re-encryption,
  allowing a CCA oracle to distinguish valid vs. tampered ciphertexts (`20/20`).
- Implicit-rejection KEM returns `K_bar = SHAKE256(z || c)` indistinguishable
  from a valid shared secret, yielding `0/20` oracle distinguishability.
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def kem_encaps(pk: bytes, m: bytes) -> tuple[bytes, bytes]:
    ct = hashlib.sha256(b"ct|" + pk + m).digest()
    ss = hashlib.sha256(b"ss|" + m + ct).digest()
    return ct, ss


def kem_decaps_explicit(pk: bytes, valid_m: bytes, ct: bytes) -> bytes | None:
    expected_ct, ss = kem_encaps(pk, valid_m)
    if not hmac.compare_digest(ct, expected_ct):
        return None
    return ss


def kem_decaps_implicit(pk: bytes, z: bytes, valid_m: bytes, ct: bytes) -> bytes:
    expected_ct, ss = kem_encaps(pk, valid_m)
    k_bar = hashlib.shake_256(z + ct).digest(32)
    return ss if hmac.compare_digest(ct, expected_ct) else k_bar


def main():
    rng = seeded_rng(247)
    trials = 20
    explicit_distinguished = 0
    implicit_distinguished = 0

    for _ in range(trials):
        pk = rng.randbytes(32)
        z = rng.randbytes(32)
        m = rng.randbytes(32)
        ct, _ = kem_encaps(pk, m)
        bad_ct = bytes([ct[0] ^ 0x01]) + ct[1:]

        # Explicit rejection leaks validity directly
        if kem_decaps_explicit(pk, m, bad_ct) is None and kem_decaps_explicit(pk, m, ct) is not None:
            explicit_distinguished += 1

        # Implicit rejection always returns a 32-byte pseudorandom key
        out_bad = kem_decaps_implicit(pk, z, m, bad_ct)
        out_good = kem_decaps_implicit(pk, z, m, ct)
        if out_bad is None or len(out_bad) != len(out_good) or out_bad == out_good:
            implicit_distinguished += 1

    assert explicit_distinguished == trials
    assert implicit_distinguished == 0
    print(f"c247_mlkem_fo_implicit_rejection: explicit_oracle={explicit_distinguished}/{trials}, implicit_ctrl={implicit_distinguished}/{trials}")


if __name__ == "__main__":
    main()
