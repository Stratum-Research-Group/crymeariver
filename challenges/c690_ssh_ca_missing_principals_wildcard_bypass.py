#!/usr/bin/env python3
"""
C690: SSH Certificate Authority Empty `valid_principals` Wildcard Trap
======================================================================
In OpenSSH, a user certificate signed with an empty `valid_principals` list
acts as a wildcard matching ANY username (including `root`) unless rejected;
strict CA verifiers require a non-empty explicit principal allowlist.
"""

KIND = "model"


def auth_ssh_cert_vuln(cert_principals: list[str], target_user: str) -> bool:
    return len(cert_principals) == 0 or target_user in cert_principals


def auth_ssh_cert_strict(cert_principals: list[str], target_user: str) -> bool:
    return len(cert_principals) > 0 and target_user in cert_principals


def main():
    assert auth_ssh_cert_vuln([], "root") is True
    assert auth_ssh_cert_strict([], "root") is False
    assert auth_ssh_cert_strict(["deploy"], "root") is False
    assert auth_ssh_cert_strict(["deploy"], "deploy") is True
    print("c690_ssh_ca_missing_principals_wildcard_bypass: empty principals matched root in lax check; strict allowlist rejects PASS")
    return {"challenge": "C690", "status": "PASS"}


if __name__ == "__main__":
    main()
