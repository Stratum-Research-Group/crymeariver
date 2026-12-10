"""C946: Container cgroup release_agent escape vs CAP_SYS_ADMIN drop guard.

Models the cgroup v1 notify_on_release + release_agent container escape
and verifies that dropping CAP_SYS_ADMIN and mounting cgroupfs read-only
blocks the escape.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def can_write_release_agent(has_cap_sys_admin: bool, cgroup_rw: bool) -> bool:
    return has_cap_sys_admin and cgroup_rw


def main() -> None:
    for _ in range(5):
        assert can_write_release_agent(True, True)

    guarded_hardened = can_write_release_agent(has_cap_sys_admin=False, cgroup_rw=False)
    assert not guarded_hardened
    assert hashlib.sha256(b"release_agent").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
