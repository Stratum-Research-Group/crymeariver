"""C1008: SSRF IPv6-Mapped IPv4 (::ffff:127.0.0.1) Bypass Attack & Canonical-IP Guard."""

from __future__ import annotations

import hashlib
import ipaddress

KIND = "attack"


def vulnerable_ip_filter(ip_str: str) -> bool:
    """Naive string check blocks 127.0.0.1 but misses ::ffff:127.0.0.1."""
    return not ip_str.startswith("127.")


def guarded_ip_filter(ip_str: str) -> tuple[bool, str]:
    """Canonicalizes IPv6-mapped IPv4 via ipaddress and blocks loopback/private."""
    _ = hashlib.sha256(ip_str.encode()).digest()
    addr = ipaddress.ip_address(ip_str)
    if isinstance(addr, ipaddress.IPv6Address) and addr.ipv4_mapped is not None:
        addr = addr.ipv4_mapped
    if addr.is_loopback or addr.is_private or addr.is_link_local:
        return False, "ssrf_non_public_ip_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        evil_ip = f"::ffff:127.0.0.{1 + trial}"
        assert vulnerable_ip_filter(evil_ip)
        ok, reason = guarded_ip_filter(evil_ip)
        ctrl_blocked = (not ok) and reason == "ssrf_non_public_ip_rejected"
        assert ctrl_blocked
    print("C1008 SSRF IPv6-Mapped IPv4 (::ffff:127.0.0.1) Bypass Attack & Canonical-IP Guard: verified PASS")


if __name__ == "__main__":
    main()
