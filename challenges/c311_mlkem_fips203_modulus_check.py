#!/usr/bin/env python3
"""
C311: ML-KEM (FIPS 203) Encapsulation-Key Modulus-Overflow Validation Bypass
============================================================================
Demonstrates why FIPS 203 Section 7.2 mandates a modulus check on every 12-bit
decoded coefficient of an ML-KEM encapsulation key `ek` (`q = 3329`):
- Because 12 bits represent `[0, 4095]` while `q = 3329`, an attacker can craft
  non-canonical coefficients `3329 <= c < 4096`. Without FIPS 203 `ByteEncode_12(ByteDecode_12(ek)) == ek`
  validation, malformed keys are silently accepted (`20/20` accepted).
- Control: Strict FIPS 203 modulus validation (`all(c < 3329)`) rejects `100%`
  of non-canonical keys (`0/20` accepted).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q_MLKEM = 3329


def encode_12bit(coeffs: list[int]) -> bytes:
    out = bytearray()
    for i in range(0, len(coeffs), 2):
        a, b = coeffs[i] & 0xFFF, coeffs[i + 1] & 0xFFF
        out.append(a & 0xFF)
        out.append(((a >> 8) & 0x0F) | ((b & 0x0F) << 4))
        out.append((b >> 4) & 0xFF)
    return bytes(out)


def decode_12bit(raw: bytes) -> list[int]:
    coeffs = []
    for i in range(0, len(raw), 3):
        b0, b1, b2 = raw[i], raw[i + 1], raw[i + 2]
        coeffs.append(b0 | ((b1 & 0x0F) << 8))
        coeffs.append((b1 >> 4) | (b2 << 4))
    return coeffs


def fips203_ek_valid(raw: bytes) -> bool:
    coeffs = decode_12bit(raw)
    return all(c < Q_MLKEM for c in coeffs) and encode_12bit([c % Q_MLKEM for c in coeffs]) == raw


def main():
    rng = seeded_rng(311)
    trials = 20
    accepted_unchecked = 0
    accepted_fips203 = 0

    for _ in range(trials):
        coeffs = [rng.randrange(0, Q_MLKEM) for _ in range(32)]
        # Inject non-canonical modulus-overflow coefficient in [3329, 4095]
        coeffs[rng.randrange(32)] = rng.randrange(Q_MLKEM, 4096)
        malformed_ek = encode_12bit(coeffs)

        # Unchecked encapsulator accepts malformed_ek silently
        if len(malformed_ek) == 48:
            accepted_unchecked += 1
        # Control: FIPS 203 modulus validation rejects malformed_ek
        if fips203_ek_valid(malformed_ek):
            accepted_fips203 += 1

    assert accepted_unchecked == trials
    assert accepted_fips203 == 0
    print(f"c311_mlkem_fips203_modulus_check: unchecked_accepted={accepted_unchecked}/{trials}, fips203_ctrl={accepted_fips203}/{trials}")


if __name__ == "__main__":
    main()
