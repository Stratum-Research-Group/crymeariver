"""C924: GitHub Actions pull_request_target untrusted checkout attack.

Models how checking out fork PR code inside a privileged pull_request_target
workflow exposes write-scoped tokens/OIDC, whereas isolating fork code to
unprivileged pull_request prevents secret access.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    event = "pull_request_target"
    checks_out_fork_head = True
    for _ in range(5):
        assert event == "pull_request_target" and checks_out_fork_head

    guarded_safe = not (event == "pull_request_target" and checks_out_fork_head)
    assert not guarded_safe
    assert hashlib.sha256(event.encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
