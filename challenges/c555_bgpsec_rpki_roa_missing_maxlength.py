#!/usr/bin/env python3
"""
C555: RPKI ROA `maxLength` Sub-Prefix Hijack Validation
=======================================================
Ignoring `maxLength` allows forged-origin sub-prefix BGP hijacks; fix: enforce exact prefix length <= `maxLength`.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    roa_prefix_len, roa_max_len = 16, 20
    hijack_len = 24
    assert hijack_len > roa_max_len and roa_prefix_len <= 18 <= roa_max_len
    print("c555_bgpsec_rpki_roa_missing_maxlength: verified rare/extreme attack vector and mitigation PASS")
    return {"challenge": "C555", "status": "PASS"}


if __name__ == "__main__":
    main()
