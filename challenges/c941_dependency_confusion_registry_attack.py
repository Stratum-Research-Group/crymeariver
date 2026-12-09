"""C941: Dependency Confusion Public-vs-Private Registry Attack & Hash-Lock Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_pkg_resolve(private_ver: int, public_ver: int) -> str:
    """Naive resolver picks highest version across all registries."""
    return "public" if public_ver > private_ver else "private"


def guarded_pkg_resolve(
    registry: str, expected_registry: str, pkg_hash: str, lock_hash: str
) -> tuple[bool, str]:
    """Hardened installer pins scoped registry and verifies --require-hashes."""
    if registry != expected_registry or pkg_hash != lock_hash:
        return False, "dependency_confusion_blocked"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        h_priv = hashlib.sha256(f"priv-{trial}".encode()).hexdigest()
        h_pub = hashlib.sha256(f"pub-{trial}".encode()).hexdigest()
        assert vulnerable_pkg_resolve(private_ver=1, public_ver=999) == "public"
        ok, reason = guarded_pkg_resolve("public", "private", h_pub, h_priv)
        ctrl_blocked = (not ok) and reason == "dependency_confusion_blocked"
        assert ctrl_blocked
    print("C941 Dependency Confusion Public-vs-Private Registry Attack & Hash-Lock Guard: verified PASS")


if __name__ == "__main__":
    main()
