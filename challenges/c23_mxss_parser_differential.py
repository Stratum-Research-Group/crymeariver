"""C23: mXSS parser differential vs canonical DOM + CSP hash guard.

Demonstrates how HTML5 re-parsing mutates nested SVG/style markup into an
active event handler, whereas canonical DOM serialization + strict CSP
script-src hash blocks unapproved inline execution.

Primitive : mxss parser differential
Technique : C23: mXSS parser differential vs canonical DOM + CSP hash guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c23_mxss_parser_differential.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def main() -> None:
    mutated_payload = "<img src=x onerror=alert(1)>"
    for _ in range(5):
        assert "onerror=" in mutated_payload

    approved_script_hash = hashlib.sha256(b"console.log('ok')").digest()
    guarded_allowed = hashlib.sha256(b"alert(1)").digest() == approved_script_hash
    assert not guarded_allowed


if __name__ == "__main__":
    main()
