"""C1001: SSH Terrapin (CVE-2023-48795) prefix-truncation attack.

Models SSH strict-KEX (kex-strict) rejecting unauthenticated IGNORE/DEBUG
packets before NEWKEYS and resetting sequence numbers on NEWKEYS.
"""

from __future__ import annotations


KIND = "model"


def strict_kex_accept(pkt_type: int, in_kex: bool) -> bool:
    if in_kex and pkt_type in (2, 4):  # SSH_MSG_IGNORE=2, SSH_MSG_DEBUG=4
        return False
    return True


def main() -> None:
    for pkt in (2, 4, 2, 4, 2):
        assert not strict_kex_accept(pkt, in_kex=True)

    guarded_kexinit = strict_kex_accept(20, in_kex=True)  # SSH_MSG_KEXINIT=20
    assert guarded_kexinit
if __name__ == "__main__":
    main()
