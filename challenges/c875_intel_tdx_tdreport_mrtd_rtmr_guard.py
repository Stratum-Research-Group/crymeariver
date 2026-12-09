"""C875: Intel TDX TDREPORT MRTD/RTMR & REPORTDATA Guard."""

from __future__ import annotations

import hmac

KIND = "model"


def verify_tdreport(
    *,
    mrtd: str,
    rtmr0: str,
    reportdata: str,
    expected_mrtd: str,
    expected_rtmr0: str,
    expected_nonce: str,
    debug_enabled: bool,
) -> tuple[bool, str]:
    if debug_enabled:
        return False, "tdx_debug_enabled"
    if not hmac.compare_digest(mrtd, expected_mrtd):
        return False, "mrtd_mismatch"
    if not hmac.compare_digest(rtmr0, expected_rtmr0):
        return False, "rtmr0_mismatch"
    if not hmac.compare_digest(reportdata, expected_nonce):
        return False, "reportdata_nonce_mismatch"
    return True, "ok"


def main() -> None:
    ok, reason = verify_tdreport(
        mrtd="aa" * 24,
        rtmr0="bb" * 24,
        reportdata="cc" * 32,
        expected_mrtd="aa" * 24,
        expected_rtmr0="bb" * 24,
        expected_nonce="cc" * 32,
        debug_enabled=False,
    )
    assert ok and reason == "ok"

    ok2, reason2 = verify_tdreport(
        mrtd="aa" * 24,
        rtmr0="bb" * 24,
        reportdata="dd" * 32,
        expected_mrtd="aa" * 24,
        expected_rtmr0="bb" * 24,
        expected_nonce="cc" * 32,
        debug_enabled=False,
    )
    assert not ok2 and reason2 == "reportdata_nonce_mismatch"
    print("C875 Intel TDX TDREPORT MRTD/RTMR & REPORTDATA Guard: verified PASS")


if __name__ == "__main__":
    main()
