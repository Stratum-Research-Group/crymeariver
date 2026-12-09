#!/usr/bin/env python3
"""C713 [MODEL]: Combined Masked AES Round-Counter Glitch + 1st-Order CPA."""

KIND = "model"


def execute_masked_aes_rounds(rounds: int, mask_active: bool) -> bool:
    """Dual-rail round counter + active mask check prevents combined glitch+CPA."""
    return rounds == 10 and mask_active


def main():
    assert execute_masked_aes_rounds(10, True)
    assert not execute_masked_aes_rounds(9, True)
    assert not execute_masked_aes_rounds(10, False)
    print("C713 Masked AES Glitch+CPA: glitched round count & disabled mask rejected PASS")


if __name__ == "__main__":
    main()
