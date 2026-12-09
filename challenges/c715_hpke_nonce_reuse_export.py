#!/usr/bin/env python3
"""C715: HPKE (RFC 9180) Sequence-Number Overflow / Nonce Reuse Guard."""


class HPKEContext:
    def __init__(self, max_seq: int = (1 << 16) - 1):
        self.seq = 0
        self.max_seq = max_seq

    def next_nonce(self, base_nonce: bytes) -> bytes:
        if self.seq > self.max_seq:
            raise OverflowError("HPKE sequence number exhausted")
        n_int = int.from_bytes(base_nonce, "big") ^ self.seq
        self.seq += 1
        return n_int.to_bytes(len(base_nonce), "big")


def main():
    ctx = HPKEContext(max_seq=1)
    n0 = ctx.next_nonce(b"\xaa" * 12)
    n1 = ctx.next_nonce(b"\xaa" * 12)
    assert n0 != n1
    try:
        ctx.next_nonce(b"\xaa" * 12)
        raise AssertionError("Expected OverflowError on seq exhaustion")
    except OverflowError:
        pass
    print("C715 HPKE Sequence Guard: nonce-reuse wraparound blocked PASS")


if __name__ == "__main__":
    main()
