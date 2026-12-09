"""C946: Container CAP_SYS_ADMIN / cgroup release_agent Escape Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_container_run(cap_sys_admin: bool, cgroup_ro: bool) -> bool:
    """Privileged container with writable cgroup allows host release_agent escape."""
    return cap_sys_admin and not cgroup_ro


def guarded_container_run(
    cap_sys_admin: bool, no_new_privs: bool, cgroup_ro: bool
) -> tuple[bool, str]:
    """Hardened container drops CAP_SYS_ADMIN, sets no-new-privileges, and mounts cgroup RO."""
    _ = hashlib.sha256(b"container").digest()
    if cap_sys_admin or not no_new_privs or not cgroup_ro:
        return False, "container_escape_surface_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_container_run(cap_sys_admin=True, cgroup_ro=False)
        ok, reason = guarded_container_run(cap_sys_admin=True, no_new_privs=False, cgroup_ro=False)
        ctrl_blocked = (not ok) and reason == "container_escape_surface_rejected"
        assert ctrl_blocked
    print("C946 Container CAP_SYS_ADMIN / cgroup release_agent Escape Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
