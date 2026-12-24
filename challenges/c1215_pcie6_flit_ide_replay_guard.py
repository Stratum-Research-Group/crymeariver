#!/usr/bin/env python3
"""
C1215 [MODEL]: PCIe 6.0 Flit-Mode IDE Link-Stream Anti-Replay Guard.
Verifies monotonic Flit-mode IDE sequence numbers and stream-ID binding.

Primitive : pcie6 flit ide replay guard
Technique : C1215 [MODEL]: PCIe 6.0 Flit-Mode IDE Link-Stream Anti-Replay Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1215_pcie6_flit_ide_replay_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class PCIe6IDEStream:
    def __init__(self, stream_id: int) -> None:
        self.stream_id = stream_id
        self.next_seq = 0

    def accept(self, stream_id: int, seq: int) -> bool:
        if stream_id != self.stream_id or seq != self.next_seq:
            return False
        self.next_seq += 1
        return True


def main() -> None:
    s = PCIe6IDEStream(stream_id=1)
    assert s.accept(1, 0)
    assert not s.accept(1, 0)
    assert not s.accept(2, 1)
    print("C1215 PCIe 6.0 Flit-Mode IDE Anti-Replay Guard: verified PASS")


if __name__ == "__main__":
    main()
