"""C1016: ML-KEM (Kyber) 12-bit NTT coefficient overflow (>= 3329) model.

Uses kyber_py.ml_kem.ML_KEM_512 to verify FIPS 203 Section 7.2 encapsulation
key modulus validation: valid keys encapsulate/decapsulate cleanly, while an
encapsulation key with a 12-bit packed coefficient >= q (3330 >= 3329) is
rejected with ValueError.
"""

from __future__ import annotations

try:
    from kyber_py.ml_kem import ML_KEM_512

    _HAS_KYBER = True
except ImportError:
    _HAS_KYBER = False

KIND = "model"


def encode_12bit_pair(c0: int, c1: int) -> bytes:
    return bytes([c0 & 0xFF, ((c0 >> 8) & 0x0F) | ((c1 & 0x0F) << 4), (c1 >> 4) & 0xFF])


def main() -> dict[str, bool]:
    if not _HAS_KYBER:
        print("skipped: kyber-py not installed")
        return {"skipped": True}

    ek, dk = ML_KEM_512.keygen()
    ss, ct = ML_KEM_512.encaps(ek)
    assert ML_KEM_512.decaps(dk, ct) == ss

    bad_ek = bytearray(ek)
    bad_ek[:3] = encode_12bit_pair(3330, 100)
    rejected = False
    try:
        ML_KEM_512.encaps(bytes(bad_ek))
    except ValueError:
        rejected = True
    assert rejected
    print("C1016 ML-KEM-512 EK Modulus Check: valid=PASS, coeff=3330 rejected=PASS")
    return {"skipped": False, "rejected": rejected}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
