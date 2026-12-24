#!/usr/bin/env python3
"""
C1306: WebAuthn / Passkey Clone-Detector `signCount` Rollback
============================================================
Vulnerable behavior:
  WebAuthn authenticators embed a monotonically increasing 32-bit
  `signCount` in `authData[33:37]` to detect cloned hardware keys. If a
  Relying Party verifies the assertion signature but ignores `signCount`
  regression (`new_count <= stored_count`), a cloned authenticator whose
  counter lags behind the legitimate device authenticates indefinitely
  without triggering clone detection.

Fix:
  When either `stored_count > 0` or `new_count > 0`, strictly require
  `new_count > stored_count`, update `stored_count = new_count`, and
  reject/lock the credential on any rollback or equality.

Primitive : webauthn signcount rollback clone
Technique : C1306: WebAuthn / Passkey Clone-Detector `signCount` Rollback
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1306_webauthn_signcount_rollback_clone.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def verify_signcount_vulnerable(stored: int, incoming: int) -> tuple[bool, int]:
    # Bug: ignores signCount rollback completely
    return True, incoming


def verify_signcount_fixed(stored: int, incoming: int) -> tuple[bool, int]:
    if (stored > 0 or incoming > 0) and incoming <= stored:
        return False, stored  # Clone detected!
    return True, incoming


def main():
    stored = 42  # Legitimate device has already signed 42 times
    cloned_incoming = 17  # Cloned hardware key still at counter 17

    ok_v, _ = verify_signcount_vulnerable(stored, cloned_incoming)
    assert ok_v, "Vulnerable RP should accept rolled-back signCount"

    ok_f, new_stored = verify_signcount_fixed(stored, cloned_incoming)
    assert not ok_f and new_stored == 42

    # Monotonic increment succeeds
    ok_next, new_stored2 = verify_signcount_fixed(stored, 43)
    assert ok_next and new_stored2 == 43

    print("c1306_webauthn_signcount_rollback_clone: cloned key with rolled-back signCount accepted without check, monotonic counter fix detects PASS")
    return {"clone_accepted_vuln": True, "clone_detected_fixed": True}


if __name__ == "__main__":
    main()
