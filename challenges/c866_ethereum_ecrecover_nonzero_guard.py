#!/usr/bin/env python3
"""
C866 [MODEL]: Ethereum `ecrecover` Zero-Address (`0x0`) Rejection Guard.
Verifies `recovered != 0x0` before comparing against `owner` or `signer`.
"""

KIND = "model"
ZERO_ADDR = "0x" + "0" * 40


def verify_ecrecover_signer(recovered: str, expected_owner: str) -> bool:
    return recovered != ZERO_ADDR and recovered.lower() == expected_owner.lower()


def main() -> None:
    owner = "0x1234567890abcdef1234567890abcdef12345678"
    assert verify_ecrecover_signer(owner, owner)
    assert not verify_ecrecover_signer(ZERO_ADDR, ZERO_ADDR)
    print("C866 Ethereum ecrecover Zero-Address Guard: verified PASS")


if __name__ == "__main__":
    main()
