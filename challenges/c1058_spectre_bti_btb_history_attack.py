"""C1058: Spectre-BTI (Spectre v2) Indirect-Branch BTB Training Attack & Retpoline Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_indirect_call(btb_poisoned: bool) -> str:
    """Poisoned BTB redirects speculative indirect call to disclosure gadget."""
    return "disclosure_gadget" if btb_poisoned else "legit_target"


def guarded_retpoline_ibrs(retpoline_enabled: bool, ibrs_enabled: bool) -> tuple[bool, str]:
    """Retpoline / eIBRS isolates indirect-branch predictions across privilege domains."""
    _ = hashlib.sha256(b"spectre-v2").digest()
    if not (retpoline_enabled or ibrs_enabled):
        return False, "spectre_bti_exposed"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_indirect_call(btb_poisoned=True) == "disclosure_gadget"
        ok_bad, reason = guarded_retpoline_ibrs(False, False)
        ok_good, _ = guarded_retpoline_ibrs(True, False)
        ctrl_enforced = (not ok_bad) and reason == "spectre_bti_exposed" and ok_good
        assert ctrl_enforced
    print("C1058 Spectre-BTI (Spectre v2) Indirect-Branch BTB Training Attack & Retpoline Guard: verified PASS")


if __name__ == "__main__":
    main()
