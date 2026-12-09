"""C943: mXSS Parser-Differential Attack & CSP Nonce / Trusted-Types Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_html_render(sanitized_html: str) -> bool:
    """Browser re-serialization mutates <math><mtext> into executable <script>."""
    return "<script>" in sanitized_html or "<mtext>" in sanitized_html


def guarded_html_render(
    has_trusted_types: bool, script_nonce: str, expected_nonce: str
) -> tuple[bool, str]:
    """Hardened renderer enforces Trusted Types and matching CSP script nonce."""
    _ = hashlib.sha256(expected_nonce.encode()).digest()
    if not has_trusted_types or script_nonce != expected_nonce:
        return False, "mxss_blocked_by_csp_trusted_types"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_html_render(f"<math><mtext><img src=x onerror=alert({trial})></mtext></math>")
        ok, reason = guarded_html_render(has_trusted_types=False, script_nonce="bad", expected_nonce=f"n-{trial}")
        ctrl_blocked = (not ok) and reason == "mxss_blocked_by_csp_trusted_types"
        assert ctrl_blocked
    print("C943 mXSS Parser-Differential Attack & CSP Nonce / Trusted-Types Guard: verified PASS")


if __name__ == "__main__":
    main()
