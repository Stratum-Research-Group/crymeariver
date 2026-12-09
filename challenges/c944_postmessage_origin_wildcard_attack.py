"""C944: postMessage Wildcard targetOrigin & Missing event.origin Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_postmessage_recv(origin: str, payload: str) -> bool:
    """Naive listener accepts postMessage from any origin."""
    _ = (origin, payload)
    return True


def guarded_postmessage_recv(origin: str, allowlist: frozenset[str], target_origin: str) -> tuple[bool, str]:
    """Hardened listener enforces exact event.origin allowlist and non-wildcard targetOrigin."""
    _ = hashlib.sha256(origin.encode()).digest()
    if target_origin == "*" or origin not in allowlist:
        return False, "postmessage_origin_rejected"
    return True, "ok"


def main() -> None:
    allowlist = frozenset({"https://app.example"})
    for trial in range(5):
        assert vulnerable_postmessage_recv(f"https://evil{trial}.tld", "steal_token")
        ok, reason = guarded_postmessage_recv(f"https://evil{trial}.tld", allowlist, "*")
        ctrl_blocked = (not ok) and reason == "postmessage_origin_rejected"
        assert ctrl_blocked
    print("C944 postMessage Wildcard targetOrigin & Missing event.origin Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
