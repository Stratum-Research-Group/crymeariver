"""C1255: Container cgroup release_agent escape vs CAP_SYS_ADMIN drop guard.

Models the cgroup v1 notify_on_release + release_agent container escape
and verifies that dropping CAP_SYS_ADMIN and mounting cgroupfs read-only
blocks the escape.

Primitive : container cgroup release agent escape
Technique : C1255: Container cgroup release_agent escape vs CAP_SYS_ADMIN drop guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1255_container_cgroup_release_agent_escape.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def can_write_release_agent(has_cap_sys_admin: bool, cgroup_rw: bool) -> bool:
    return has_cap_sys_admin and cgroup_rw


def main() -> None:
    for _ in range(5):
        assert can_write_release_agent(True, True)

    guarded_hardened = can_write_release_agent(has_cap_sys_admin=False, cgroup_rw=False)
    assert not guarded_hardened
if __name__ == "__main__":
    main()
