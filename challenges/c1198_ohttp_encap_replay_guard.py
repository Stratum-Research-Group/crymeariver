#!/usr/bin/env python3
"""
C1198 [MODEL]: Oblivious HTTP (RFC 9458) Gateway HPKE Encapsulated-Key Replay Guard.
Verifies single-use HPKE encapsulated-key (enc) tracking at the OHTTP gateway
to block cross-relay request replay.

Primitive : ohttp encap replay guard
Technique : C1198 [MODEL]: Oblivious HTTP (RFC 9458) Gateway HPKE Encapsulated-Key Replay Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1198_ohttp_encap_replay_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class OHTTPGatewayGuard:
    def __init__(self) -> None:
        self.seen_encs: set[bytes] = set()

    def accept_encapsulated_request(self, enc: bytes) -> bool:
        if len(enc) != 32 or enc in self.seen_encs:
            return False
        self.seen_encs.add(enc)
        return True


def main() -> None:
    gw = OHTTPGatewayGuard()
    enc1 = b"\x11" * 32
    assert gw.accept_encapsulated_request(enc1)
    assert not gw.accept_encapsulated_request(enc1)
    assert not gw.accept_encapsulated_request(b"\x22" * 16)
    print("C1198 OHTTP Encapsulated-Key Replay Guard: verified PASS")


if __name__ == "__main__":
    main()
