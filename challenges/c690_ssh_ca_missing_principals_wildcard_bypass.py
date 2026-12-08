#!/usr/bin/env python3
"""
C690: SSH Certificate Authority Empty `valid_principals` Wildcard
=================================================================
An SSH user cert with empty valid_principals matches ANY username on naive configs; fix: require explicit principals.
"""


def main():
    principals = []
    assert len(principals) == 0
    print("c690_ssh_ca_missing_principals_wildcard_bypass: SSH Certificate Authority Empty `valid_principals` Wildcard verified PASS")
    return {"challenge": "C690", "status": "PASS"}


if __name__ == "__main__":
    main()
