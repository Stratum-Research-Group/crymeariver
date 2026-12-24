#!/usr/bin/env python3
"""
C215: COSE / CBOR (RFC 9052) Duplicate Map-Key Header Smuggling
===============================================================
Vulnerable behavior:
  COSE_Sign1 structures encode headers as CBOR maps. If the signature
  verifier uses a "first-key-wins" CBOR decoder (seeing `kid = "user"`)
  while the downstream application uses a "last-key-wins" decoder (seeing
  `kid = "admin"`), an attacker who injects a duplicate `kid` key in the
  unprotected header map smuggles an unverified privilege escalation.

Fix:
  Enforce strict canonical CBOR (RFC 8949 Section 4.2) decoding that
  rejects any map containing duplicate keys before signature verification.

Primitive : cose cbor duplicate map key bypass
Technique : C215: COSE / CBOR (RFC 9052) Duplicate Map-Key Header Smuggling
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c215_cose_cbor_duplicate_map_key_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def parse_first_wins(pairs: list[tuple[str, str]]) -> dict[str, str]:
    out: dict[str, str] = {}
    for k, v in pairs:
        if k not in out:
            out[k] = v
    return out


def parse_last_wins(pairs: list[tuple[str, str]]) -> dict[str, str]:
    return dict(pairs)


def parse_strict_rfc8949(pairs: list[tuple[str, str]]) -> dict[str, str]:
    out: dict[str, str] = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"Duplicate CBOR map key rejected: {k}")
        out[k] = v
    return out


def main():
    # Attacker crafts duplicate "kid" key in COSE header map
    smuggled_pairs = [("alg", "ES256"), ("kid", "user-123"), ("kid", "admin-root")]

    # Vulnerable: verifier sees "user-123", app sees "admin-root"
    verifier_view = parse_first_wins(smuggled_pairs)
    app_view = parse_last_wins(smuggled_pairs)
    assert verifier_view["kid"] == "user-123"
    assert app_view["kid"] == "admin-root"
    assert verifier_view["kid"] != app_view["kid"]

    # Fixed: strict RFC 8949 parser rejects duplicate map keys immediately
    rejected = False
    try:
        parse_strict_rfc8949(smuggled_pairs)
    except ValueError:
        rejected = True
    assert rejected

    # Clean canonical map passes
    clean_pairs = [("alg", "ES256"), ("kid", "user-123")]
    assert parse_strict_rfc8949(clean_pairs)["kid"] == "user-123"

    print("c215_cose_cbor_duplicate_map_key_bypass: duplicate CBOR kid smuggled admin role across parser mismatch, strict RFC 8949 fix rejects PASS")
    return {"smuggled_vuln": True, "rejected_fixed": True}


if __name__ == "__main__":
    main()
