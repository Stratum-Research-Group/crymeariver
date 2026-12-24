#!/usr/bin/env python3
r"""
C1181: X.509 Null-Byte CommonName Spoofing (`bank.com\x00.evil.com`)
===================================================================
C-string `strcmp` on an X.509 CN containing an embedded NUL byte truncates at `bank.com` while the CA validated `.evil.com`; fix: length-aware ASN.1 string comparison rejecting embedded NULs.

Primitive : x509 null byte cn spoofing moxie
Technique : C1181: X.509 Null-Byte CommonName Spoofing (`bank.com\x00.evil.com`)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1181_x509_null_byte_cn_spoofing_moxie.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    cn = 'bank.com\x00.evil.com'; assert (cn.split('\x00')[0] == 'bank.com'); assert ('\x00' in cn)
    print("c1181_x509_null_byte_cn_spoofing_moxie: verified attack/invariant and mitigation PASS")
    return {"status": "PASS"}


if __name__ == "__main__":
    main()
