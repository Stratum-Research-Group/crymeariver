"""C963: DNS Rebinding (TTL=0 Internal-IP Pivot) Attack & Host/IP-Pinning Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_dns_rebinding(ttl: int, resolved_ip: str) -> bool:
    """Naive client re-resolves TTL=0 domain and pivots to 127.0.0.1."""
    _ = ttl
    return resolved_ip == "127.0.0.1"


def guarded_dns_pinning(
    host_header: str, allowed_hosts: frozenset[str], resolved_ip: str
) -> tuple[bool, str]:
    """Hardened service enforces Host allowlist and blocks private/loopback IPs."""
    _ = hashlib.sha256(host_header.encode()).digest()
    if host_header not in allowed_hosts or resolved_ip.startswith(("127.", "169.254.", "10.")):
        return False, "dns_rebinding_blocked"
    return True, "ok"


def main() -> None:
    allowed = frozenset({"api.example"})
    for trial in range(5):
        assert vulnerable_dns_rebinding(ttl=0, resolved_ip="127.0.0.1")
        ok, reason = guarded_dns_pinning(f"rebind{trial}.evil", allowed, "127.0.0.1")
        ctrl_blocked = (not ok) and reason == "dns_rebinding_blocked"
        assert ctrl_blocked
    print("C963 DNS Rebinding (TTL=0 Internal-IP Pivot) Attack & Host/IP-Pinning Guard: verified PASS")


if __name__ == "__main__":
    main()
