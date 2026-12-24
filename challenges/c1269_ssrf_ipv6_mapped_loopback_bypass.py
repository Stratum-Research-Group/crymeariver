"""C1269: SSRF IPv6-mapped IPv4 loopback (::ffff:127.0.0.1) bypass attack.

Unwraps IPv6-mapped IPv4 addresses via ipaddress.IPv6Address.ipv4_mapped
before checking is_loopback/is_private, blocking ::ffff:127.0.0.1 SSRF.

Primitive : ssrf ipv6 mapped loopback bypass
Technique : C1269: SSRF IPv6-mapped IPv4 loopback (::ffff:127.0.0.1) bypass attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1269_ssrf_ipv6_mapped_loopback_bypass.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import ipaddress

KIND = "model"


def is_allowed_ip(ip_str: str) -> bool:
    ip = ipaddress.ip_address(ip_str)
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    return not (ip.is_loopback or ip.is_private or ip.is_link_local)


def main() -> None:
    for _ in range(5):
        assert not is_allowed_ip("::ffff:127.0.0.1")

    guarded_public = is_allowed_ip("93.184.216.34")
    assert guarded_public
if __name__ == "__main__":
    main()
