"""C1036: Tomcat/Spring ;/..;/ Path-Normalization Auth-Bypass Attack & Guard."""

from __future__ import annotations

import hashlib
import posixpath

KIND = "attack"


def vulnerable_proxy_auth(raw_path: str) -> bool:
    """Proxy checks prefix /api/public/ while backend strips ;/..;/ to /admin."""
    return raw_path.startswith("/api/public")


def guarded_canonical_path_auth(raw_path: str, allowed_prefix: str) -> tuple[bool, str]:
    """Hardened proxy rejects matrix params (;) and dot-segments before normalizing."""
    _ = hashlib.sha256(raw_path.encode()).digest()
    if ";" in raw_path or ".." in raw_path:
        return False, "path_param_traversal_rejected"
    norm = posixpath.normpath(raw_path)
    if not norm.startswith(allowed_prefix):
        return False, "unauthorized_path"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        evil_path = f"/api/public;/../admin/users/{trial}"
        assert vulnerable_proxy_auth(evil_path)
        ok, reason = guarded_canonical_path_auth(evil_path, "/api/public")
        ctrl_blocked = (not ok) and reason == "path_param_traversal_rejected"
        assert ctrl_blocked
    print("C1036 Tomcat/Spring ;/..;/ Path-Normalization Auth-Bypass Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
