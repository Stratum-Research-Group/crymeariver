#!/usr/bin/env python3
"""
C1238 [MODEL]: OAuth 2.1 PAR (RFC 9126) `request_uri` Single-Use & Client-Binding Guard.
Verifies single-use `request_uri` redemption and exact `client_id` binding.

Primitive : oauth21 par request uri guard
Technique : C1238 [MODEL]: OAuth 2.1 PAR (RFC 9126) `request_uri` Single-Use & Client-Binding Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1238_oauth21_par_request_uri_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class PARStore:
    def __init__(self) -> None:
        self.pending: dict[str, str] = {}

    def register(self, request_uri: str, client_id: str) -> None:
        self.pending[request_uri] = client_id

    def redeem(self, request_uri: str, client_id: str) -> bool:
        owner = self.pending.get(request_uri)
        if owner is None or owner != client_id:
            return False
        del self.pending[request_uri]
        return True


def main() -> None:
    par = PARStore()
    par.register("urn:ietf:params:oauth:request_uri:abc", "client-1")
    assert not par.redeem("urn:ietf:params:oauth:request_uri:abc", "evil-client")
    assert par.redeem("urn:ietf:params:oauth:request_uri:abc", "client-1")
    assert not par.redeem("urn:ietf:params:oauth:request_uri:abc", "client-1")
    print("C1238 OAuth 2.1 PAR request_uri Single-Use Guard: verified PASS")


if __name__ == "__main__":
    main()
