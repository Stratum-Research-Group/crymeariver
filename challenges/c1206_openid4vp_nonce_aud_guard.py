#!/usr/bin/env python3
"""
C1206 [MODEL]: OpenID4VP Verifiable Presentation `nonce` & `aud` Replay Guard.
Verifies single-use verifier `nonce` and exact `aud == client_id` binding.

Primitive : openid4vp nonce aud guard
Technique : C1206 [MODEL]: OpenID4VP Verifiable Presentation `nonce` & `aud` Replay Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1206_openid4vp_nonce_aud_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class OpenID4VPVerifier:
    def __init__(self, client_id: str) -> None:
        self.client_id = client_id
        self.used_nonces: set[str] = set()

    def accept(self, aud: str, nonce: str) -> bool:
        if aud != self.client_id or not nonce or nonce in self.used_nonces:
            return False
        self.used_nonces.add(nonce)
        return True


def main() -> None:
    v = OpenID4VPVerifier("https://rp.example.com")
    assert v.accept("https://rp.example.com", "nonce-1")
    assert not v.accept("https://rp.example.com", "nonce-1")
    assert not v.accept("https://evil.example.com", "nonce-2")
    print("C1206 OpenID4VP Nonce & Audience Replay Guard: verified PASS")


if __name__ == "__main__":
    main()
