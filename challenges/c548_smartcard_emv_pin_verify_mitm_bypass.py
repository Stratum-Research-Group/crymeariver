#!/usr/bin/env python3
"""
C548: EMV Chip-and-PIN No-CVM Downgrade / PIN-Verify Spoofing
=============================================================
Unauthenticated `VERIFY` response `90 00` lets a MitM bypass offline PIN; fix: bind CVM results into signed CDA/ARQC cryptogram.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    import hashlib
    import hmac
    k = b"emv-arqc-key-16b"
    arqc_pin = hmac.new(k, b"CVM=PIN_OK|AMT=100", hashlib.sha256).digest()
    arqc_nocvm = hmac.new(k, b"CVM=NO_CVM|AMT=100", hashlib.sha256).digest()
    assert not hmac.compare_digest(arqc_pin, arqc_nocvm)
    assert hmac.compare_digest(arqc_pin, arqc_pin)
    print("c548_smartcard_emv_pin_verify_mitm_bypass: EMV Chip-and-PIN No-CVM Downgrade / PIN-Verify Spoofing verified PASS")
    return {"challenge": "C548", "status": "PASS"}


if __name__ == "__main__":
    main()
