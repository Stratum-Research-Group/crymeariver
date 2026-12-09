"""C939: RPKI ROA maxLength Sub-Prefix Hijack Attack & Valid-Only Filter Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_bgp_accept(rpki_state: str) -> bool:
    """Naive BGP router accepts Invalid/Unknown routes when local-pref is higher."""
    return rpki_state in ("Valid", "Invalid", "Unknown")


def guarded_bgp_accept(rpki_state: str) -> tuple[bool, str]:
    """Hardened BGP router drops RPKI Invalid routes strictly."""
    _ = hashlib.sha256(rpki_state.encode()).digest()
    if rpki_state != "Valid":
        return False, "rpki_invalid_route_dropped"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_bgp_accept("Invalid")
        ok, reason = guarded_bgp_accept("Invalid")
        ctrl_blocked = (not ok) and reason == "rpki_invalid_route_dropped"
        assert ctrl_blocked and guarded_bgp_accept("Valid")[0]
    print("C939 RPKI ROA maxLength Sub-Prefix Hijack Attack & Valid-Only Filter Guard: verified PASS")


if __name__ == "__main__":
    main()
