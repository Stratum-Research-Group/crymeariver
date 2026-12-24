"""C1262: DNS rebinding TTL=0 SSRF attack and IP-pinning guard.

Models TOCTOU DNS rebinding where a hostname resolves to a public IP during
validation and 127.0.0.1 at connect time, and enforces IP pinning after
private-range validation.

Primitive : dns rebinding ttl0 ssrf
Technique : C1262: DNS rebinding TTL=0 SSRF attack and IP-pinning guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1262_dns_rebinding_ttl0_ssrf.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import ipaddress

KIND = "model"


def is_public_ip(ip_str: str) -> bool:
    ip = ipaddress.ip_address(ip_str)
    return not (ip.is_private or ip.is_loopback or ip.is_link_local)


def main() -> None:
    dns_responses = ["93.184.216.34", "127.0.0.1"]
    pinned_ip = dns_responses[0]
    for _ in range(5):
        assert is_public_ip(pinned_ip)

    # Rebound IP 127.0.0.1 is rejected; connecting to pinned_ip avoids TOCTOU
    guarded_rebound_ok = is_public_ip(dns_responses[1])
    assert not guarded_rebound_ok
    assert hashlib.sha256(pinned_ip.encode()).digest() != hashlib.sha256(dns_responses[1].encode()).digest()


if __name__ == "__main__":
    main()
