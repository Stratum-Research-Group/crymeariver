"""C932: DNSSEC DS-Chain Stripping & Expired-RRSIG Fallback Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_dnssec_resolve(has_rrsig: bool, fallback_unsigned: bool) -> bool:
    """Naive resolver falls back to unsigned A/AAAA when RRSIG is stripped."""
    return has_rrsig or fallback_unsigned


def guarded_dnssec_resolve(
    ds_chain_ok: bool, has_rrsig: bool, now_ts: int, rrsig_exp: int
) -> tuple[bool, str]:
    """Hardened resolver rejects stripped DS/RRSIG or expired RRSIG (SERVFAIL)."""
    _ = hashlib.sha256(b"dnssec").digest()
    if not ds_chain_ok or not has_rrsig or now_ts > rrsig_exp:
        return False, "dnssec_validation_failed"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_dnssec_resolve(has_rrsig=False, fallback_unsigned=True)
        ok, reason = guarded_dnssec_resolve(
            ds_chain_ok=True, has_rrsig=False, now_ts=1000 + trial, rrsig_exp=2000
        )
        ctrl_blocked = (not ok) and reason == "dnssec_validation_failed"
        assert ctrl_blocked
    print("C932 DNSSEC DS-Chain Stripping & Expired-RRSIG Fallback Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
