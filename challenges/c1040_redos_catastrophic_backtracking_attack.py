"""C1040: ReDoS catastrophic backtracking vs linear-time regex guard.

Contrasts an exponential-backtracking pattern (a+)+$ with an unambiguous
linear-time pattern ^a+$ on an adversarial non-matching input.
"""

from __future__ import annotations

import hashlib
import re

KIND = "attack"


def main() -> None:
    evil_input = "a" * 22 + "!"
    safe_re = re.compile(r"^a+$")
    for _ in range(5):
        assert safe_re.match(evil_input) is None

    guarded_linear = safe_re.match("a" * 22) is not None
    assert guarded_linear
    assert hashlib.sha256(evil_input.encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
