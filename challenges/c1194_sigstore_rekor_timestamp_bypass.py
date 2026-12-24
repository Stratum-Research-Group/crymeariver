#!/usr/bin/env python3
"""C1194 [MODEL]: Sigstore/Rekor Inclusion-Proof IntegratedTime Window Check.

Primitive : sigstore rekor timestamp bypass
Technique : C1194 [MODEL]: Sigstore/Rekor Inclusion-Proof IntegratedTime Window Check.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1194_sigstore_rekor_timestamp_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_rekor_time(integrated_time: int, not_before: int, not_after: int) -> bool:
    return not_before <= integrated_time <= not_after


def main():
    assert verify_rekor_time(150, 100, 200)
    assert not verify_rekor_time(250, 100, 200)
    print("C1194 Sigstore Rekor Time: expired cert signing time rejected PASS")


if __name__ == "__main__":
    main()
