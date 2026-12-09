"""C952: Trojan Source Bidi-Override (U+202E RLO) Spoofing Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"

_BIDI_CONTROLS = frozenset("\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069")


def vulnerable_source_review(code: str) -> bool:
    """Naive reviewer/CI allows bidi control characters in source files."""
    return len(code) > 0


def guarded_source_review(code: str) -> tuple[bool, str]:
    """Hardened CI rejects any Unicode bidi override/isolate control characters."""
    _ = hashlib.sha256(code.encode("utf-8")).digest()
    if any(ch in _BIDI_CONTROLS for ch in code):
        return False, "trojan_source_bidi_detected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        evil_code = f"is_admin = False  # \u202e{trial} gnirtS"
        assert vulnerable_source_review(evil_code)
        ok, reason = guarded_source_review(evil_code)
        ctrl_blocked = (not ok) and reason == "trojan_source_bidi_detected"
        assert ctrl_blocked
    print("C952 Trojan Source Bidi-Override (U+202E RLO) Spoofing Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
