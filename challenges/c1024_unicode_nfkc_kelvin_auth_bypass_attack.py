"""C1024: Unicode NFKC Normalization Auth-Bypass (\\u212a Kelvin K -> k) Attack & Guard."""

from __future__ import annotations

import hashlib
import unicodedata

KIND = "attack"


def vulnerable_username_register(username: str, existing: set[str]) -> bool:
    """Checking uniqueness before NFKC normalization lets 'admin\\u212a' bypass."""
    return username not in existing


def guarded_nfkc_register(username: str, existing_nfkc: set[str]) -> tuple[bool, str]:
    """Hardened auth normalizes NFKC + casefold before uniqueness & lookup."""
    norm = unicodedata.normalize("NFKC", username).casefold()
    _ = hashlib.sha256(norm.encode("utf-8")).digest()
    if norm in existing_nfkc:
        return False, "unicode_nfkc_collision_rejected"
    existing_nfkc.add(norm)
    return True, "ok"


def main() -> None:
    for trial in range(5):
        existing_raw = {f"userk{trial}"}
        existing_norm = {unicodedata.normalize("NFKC", u).casefold() for u in existing_raw}
        spoof = f"user\u212a{trial}"
        assert vulnerable_username_register(spoof, existing_raw)
        ok, reason = guarded_nfkc_register(spoof, existing_norm)
        ctrl_blocked = (not ok) and reason == "unicode_nfkc_collision_rejected"
        assert ctrl_blocked
    print("C1024 Unicode NFKC Normalization Auth-Bypass (\\u212a Kelvin K -> k) Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
