#!/usr/bin/env python3
"""
C675 [MODEL]: SSH `RevokedKeys` KRL Serial-Number & Key-Hash Guard.
Verifies that revoked SSH certificate serial numbers and key SHA-256 hashes
are rejected during user/host authentication.
"""

KIND = "model"


def accept_ssh_cert(serial: int, revoked_serials: set[int], key_fp: str, revoked_fps: set[str]) -> bool:
    return serial not in revoked_serials and key_fp not in revoked_fps


def main() -> None:
    assert accept_ssh_cert(105, {101, 102}, "SHA256:good", {"SHA256:revoked"})
    assert not accept_ssh_cert(101, {101, 102}, "SHA256:good", {"SHA256:revoked"})
    assert not accept_ssh_cert(105, {101, 102}, "SHA256:revoked", {"SHA256:revoked"})
    print("C675 SSH KRL Revoked Serial & Key-Hash Guard: verified PASS")


if __name__ == "__main__":
    main()
