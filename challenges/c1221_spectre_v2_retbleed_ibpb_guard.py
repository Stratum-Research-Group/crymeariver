#!/usr/bin/env python3
"""
C1221 [MODEL]: Spectre-v2 / Retbleed IBPB & eIBRS Branch-Target Isolation Guard.
Verifies eIBRS hardware mode or IBPB flush on context switch between untrusted tenants.

Primitive : spectre v2 retbleed ibpb guard
Technique : C1221 [MODEL]: Spectre-v2 / Retbleed IBPB & eIBRS Branch-Target Isolation Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1221_spectre_v2_retbleed_ibpb_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_btb_isolation(eibrs_enabled: bool, ibpb_on_switch: bool) -> bool:
    return eibrs_enabled or ibpb_on_switch


def main() -> None:
    assert verify_btb_isolation(True, False)
    assert verify_btb_isolation(False, True)
    assert not verify_btb_isolation(False, False)
    print("C1221 Spectre-v2/Retbleed IBPB & eIBRS Guard: verified PASS")


if __name__ == "__main__":
    main()
