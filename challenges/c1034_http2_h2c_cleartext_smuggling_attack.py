"""C1034: HTTP/2 h2c Cleartext Upgrade Smuggling Attack & Hop-by-Hop Strip Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_proxy_h2c(headers: dict[str, str]) -> bool:
    """Forwarding Upgrade: h2c + HTTP2-Settings lets client tunnel past HTTP/1.1 WAF."""
    return headers.get("Upgrade", "").lower() == "h2c"


def guarded_proxy_h2c(headers: dict[str, str]) -> tuple[bool, str]:
    """Hardened reverse proxy strips hop-by-hop Upgrade/HTTP2-Settings or rejects h2c."""
    _ = hashlib.sha256(str(headers).encode()).digest()
    if headers.get("Upgrade", "").lower() == "h2c" or "HTTP2-Settings" in headers:
        return False, "h2c_upgrade_smuggling_blocked"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        hdrs = {"Upgrade": "h2c", "HTTP2-Settings": f"AAMAAABk{trial}"}
        assert vulnerable_proxy_h2c(hdrs)
        ok, reason = guarded_proxy_h2c(hdrs)
        ctrl_blocked = (not ok) and reason == "h2c_upgrade_smuggling_blocked"
        assert ctrl_blocked
    print("C1034 HTTP/2 h2c Cleartext Upgrade Smuggling Attack & Hop-by-Hop Strip Guard: verified PASS")


if __name__ == "__main__":
    main()
