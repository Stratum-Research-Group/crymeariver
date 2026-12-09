"""
C722 [MODEL]: XMSS Stateful Index Reuse Detection Model.
Detects two-time WOTS+ signature generation under the same leaf index 0
vs safe monotonic index advancement.
"""

import hashlib

KIND = "model"


class XMSSSigner:
    def __init__(self, seed: bytes, allow_reuse: bool = False) -> None:
        self.seed = seed
        self.index = 0
        self.allow_reuse = allow_reuse

    def sign(self, msg: bytes) -> tuple[int, bytes]:
        idx = self.index
        sig = hashlib.sha256(self.seed + idx.to_bytes(4, "big") + msg).digest()
        if not self.allow_reuse:
            self.index += 1
        return idx, sig


def detect_index_reuse(records: list[tuple[int, bytes]]) -> bool:
    seen_indices: dict[int, bytes] = {}
    for idx, sig in records:
        if idx in seen_indices and seen_indices[idx] != sig:
            return True
        seen_indices[idx] = sig
    return False


def main() -> None:
    buggy = XMSSSigner(b"xmss-seed", allow_reuse=True)
    r1 = buggy.sign(b"msg-one")
    r2 = buggy.sign(b"msg-two")
    assert r1[0] == 0 and r2[0] == 0
    assert detect_index_reuse([r1, r2]) is True, "Must detect two-time signature at index 0"

    safe = XMSSSigner(b"xmss-seed", allow_reuse=False)
    s1 = safe.sign(b"msg-one")
    s2 = safe.sign(b"msg-two")
    assert s1[0] == 0 and s2[0] == 1
    assert detect_index_reuse([s1, s2]) is False, "Monotonic index advance must not trigger reuse"
    print("C722 PASS: XMSS index-0 reuse detection vs monotonic advance verified")


if __name__ == "__main__":
    main()
