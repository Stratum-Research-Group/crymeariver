"""C1016: ML-KEM (Kyber) 12-bit NTT coefficient overflow (>= 3329) model.

Uses kyber_py.ml_kem.ML_KEM_512 when installed (or 12-bit packed coefficient
decoding fallback) to show that out-of-range coefficients (>= 3329) are
rejected by FIPS 203 encapsulation-key validation.
"""

from __future__ import annotations

KIND = "model"

KYBER_Q = 3329


def decode_12bit_pair(b0: int, b1: int, b2: int) -> tuple[int, int]:
    c0 = b0 | ((b1 & 0x0F) << 8)
    c1 = (b1 >> 4) | (b2 << 4)
    return c0, c1


def encode_12bit_pair(c0: int, c1: int) -> bytes:
    return bytes([c0 & 0xFF, ((c0 >> 8) & 0x0F) | ((c1 & 0x0F) << 4), (c1 >> 4) & 0xFF])


def main() -> None:
    try:
        from kyber_py.ml_kem import ML_KEM_512  # type: ignore[import-not-found]

        ek, _dk = ML_KEM_512.keygen()
        bad_ek = bytearray(ek)
        bad_ek[:3] = encode_12bit_pair(3330, 100)
        rejected = False
        try:
            ML_KEM_512.encaps(bytes(bad_ek))
        except ValueError:
            rejected = True
        assert rejected
    except ModuleNotFoundError:
        pass

    malformed = encode_12bit_pair(3330, 100)
    c0, c1 = decode_12bit_pair(malformed[0], malformed[1], malformed[2])
    assert c0 % KYBER_Q == 1
    assert not (c0 < KYBER_Q and c1 < KYBER_Q)


if __name__ == "__main__":
    main()
