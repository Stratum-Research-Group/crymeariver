#!/usr/bin/env python3
"""
C760 [MODEL]: TLS ECH (RFC 9849) retry_configs Authenticated Downgrade Guard.
Verifies that ECH retry_configs are only accepted over a certificate-verified
public_name TLS handshake and match the configured ECHConfigList version.
"""

KIND = "model"


def accept_ech_retry_configs(cert_verified: bool, public_name: str, san_list: list[str], ech_version: int) -> bool:
    if not cert_verified:
        return False
    if public_name not in san_list:
        return False
    return ech_version == 0xFE0D  # RFC 9849 ECHConfig version


def main() -> None:
    assert accept_ech_retry_configs(True, "ech-public.example", ["ech-public.example"], 0xFE0D)
    assert not accept_ech_retry_configs(False, "ech-public.example", ["ech-public.example"], 0xFE0D)
    assert not accept_ech_retry_configs(True, "ech-public.example", ["other.example"], 0xFE0D)
    assert not accept_ech_retry_configs(True, "ech-public.example", ["ech-public.example"], 0x0001)
    print("C760 TLS ECH retry_configs Downgrade Guard: verified PASS")


if __name__ == "__main__":
    main()
