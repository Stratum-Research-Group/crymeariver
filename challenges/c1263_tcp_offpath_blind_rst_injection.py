"""C1263: TCP off-path blind RST injection vs RFC 5961 exact-SEQ + PRF ISN guard.

Models RFC 5961 exact-sequence RST validation and HMAC-SHA256 ISN generation,
rejecting off-path blind RST packets outside RCV.NXT.

Primitive : tcp offpath blind rst injection
Technique : C1263: TCP off-path blind RST injection vs RFC 5961 exact-SEQ + PRF ISN guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1263_tcp_offpath_blind_rst_injection.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "model"


def rfc5961_rst_accept(seq: int, rcv_nxt: int) -> bool:
    return seq == rcv_nxt


def main() -> None:
    isn_key = hashlib.sha256(b"tcp-isn-secret").digest()
    rcv_nxt = int.from_bytes(hmac.new(isn_key, b"tuple4", hashlib.sha256).digest()[:4], "big")
    for _ in range(5):
        assert rfc5961_rst_accept(rcv_nxt, rcv_nxt)

    guarded_offpath = rfc5961_rst_accept((rcv_nxt + 1024) % (2**32), rcv_nxt)
    assert not guarded_offpath


if __name__ == "__main__":
    main()
