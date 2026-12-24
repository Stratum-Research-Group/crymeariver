#!/usr/bin/env python3
"""
C1234 [MODEL]: AMD SEV-SNP `SNP_REPORT` `POLICY.DEBUG == 0` & `VMPL == 0` Guard.
Verifies that production SEV-SNP attestation rejects debuggable guests and
non-zero VMPL privilege levels.

Primitive : sev snp policy debug vmpl guard
Technique : C1234 [MODEL]: AMD SEV-SNP `SNP_REPORT` `POLICY.DEBUG == 0` & `VMPL == 0` Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1234_sev_snp_policy_debug_vmpl_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_snp_policy(debug_enabled: bool, vmpl: int, smt_allowed: bool) -> bool:
    return (not debug_enabled) and vmpl == 0 and isinstance(smt_allowed, bool)


def main() -> None:
    assert verify_snp_policy(debug_enabled=False, vmpl=0, smt_allowed=False)
    assert not verify_snp_policy(debug_enabled=True, vmpl=0, smt_allowed=False)
    assert not verify_snp_policy(debug_enabled=False, vmpl=1, smt_allowed=False)
    print("C1234 AMD SEV-SNP POLICY.DEBUG & VMPL Guard: verified PASS")


if __name__ == "__main__":
    main()
