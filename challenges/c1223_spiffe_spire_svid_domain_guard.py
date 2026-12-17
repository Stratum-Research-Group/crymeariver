#!/usr/bin/env python3
"""
C1223 [MODEL]: SPIFFE / SPIRE SVID Workload-Identity Trust-Domain Pinning Guard.
Verifies exact `spiffe://<trust_domain>/<path>` SAN URI prefix pinning.
"""

KIND = "model"


def verify_spiffe_svid(spiffe_id: str, expected_domain: str) -> bool:
    prefix = f"spiffe://{expected_domain}/"
    return spiffe_id.startswith(prefix) and len(spiffe_id) > len(prefix)


def main() -> None:
    assert verify_spiffe_svid("spiffe://prod.corp/ns/payments/sa/api", "prod.corp")
    assert not verify_spiffe_svid("spiffe://evil.corp/ns/payments/sa/api", "prod.corp")
    assert not verify_spiffe_svid("spiffe://prod.corp.evil/sa/api", "prod.corp")
    print("C1223 SPIFFE/SPIRE SVID Trust-Domain Pinning Guard: verified PASS")


if __name__ == "__main__":
    main()
