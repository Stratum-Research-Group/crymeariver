#!/usr/bin/env python3
"""C554 [MODEL]: zkVM Guest-Memory Unaligned-Read Soundness."""

KIND = "model"


def verify_aligned_word_read(addr: int) -> bool:
    return (addr & 0x3) == 0


def main():
    assert verify_aligned_word_read(0x1000)
    assert not verify_aligned_word_read(0x1002)
    print("C554 zkVM Memory Alignment: unaligned 32-bit guest read rejected PASS")


if __name__ == "__main__":
    main()
