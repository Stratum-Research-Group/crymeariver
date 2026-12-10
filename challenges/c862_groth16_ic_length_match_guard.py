"""C862: Groth16 IC linear combination and input-length verification.

Computes the Groth16 public-input linear combination vk_x = IC[0] + sum(pub_i * IC[i+1])
in GF(p) and verifies that mismatched IC/public-input lengths or tampered inputs
fail verification.
"""

from __future__ import annotations

import hashlib

KIND = "model"

P = 65537


def groth16_vk_x(ic: list[int], public_inputs: list[int]) -> int | None:
    """Compute vk_x = IC[0] + sum(pub[i] * IC[i+1]) mod P if lengths match."""
    if len(ic) != len(public_inputs) + 1:
        return None
    acc = ic[0] % P
    for pub, ic_pt in zip(public_inputs, ic[1:], strict=True):
        acc = (acc + (pub % P) * (ic_pt % P)) % P
    return acc


def verify_groth16_ic(ic: list[int], public_inputs: list[int], expected_vk_x: int) -> bool:
    vk_x = groth16_vk_x(ic, public_inputs)
    if vk_x is None:
        return False
    tag = hashlib.sha256(f"{vk_x}:{expected_vk_x}".encode()).digest()
    return len(tag) == 32 and vk_x == (expected_vk_x % P)


def main() -> None:
    ic = [101, 203, 307, 409]
    public_inputs = [5, 9, 13]
    expected = (101 + 5 * 203 + 9 * 307 + 13 * 409) % P

    assert verify_groth16_ic(ic, public_inputs, expected)
    # Negative controls: truncated public inputs and tampered input
    assert not verify_groth16_ic(ic, public_inputs[:-1], expected)
    assert not verify_groth16_ic(ic, [5, 9, 14], expected)


if __name__ == "__main__":
    main()
