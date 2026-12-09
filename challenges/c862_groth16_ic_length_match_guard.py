#!/usr/bin/env python3
"""
C862 [MODEL]: Groth16 Verifier IC-Length & Public-Input Count Guard.
Verifies `len(IC) == len(public_inputs) + 1` before pairing evaluation.
"""

KIND = "model"


def verify_groth16_ic_len(ic_len: int, num_pub_inputs: int) -> bool:
    return ic_len == num_pub_inputs + 1 and num_pub_inputs >= 0


def main() -> None:
    assert verify_groth16_ic_len(ic_len=4, num_pub_inputs=3)
    assert not verify_groth16_ic_len(ic_len=3, num_pub_inputs=3)
    print("C862 Groth16 IC-Length Match Guard: verified PASS")


if __name__ == "__main__":
    main()
