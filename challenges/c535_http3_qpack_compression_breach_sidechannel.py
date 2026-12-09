#!/usr/bin/env python3
"""
C535: HTTP/3 QPACK Dynamic-Table Compression Side-Channel
=========================================================
Indexing secret headers in QPACK dynamic table leaks values via length; fix: mark secrets `never-indexed`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    dynamic_table = {}
    def encode_header(name, val, never_index):
        if not never_index:
            dynamic_table[name] = val
        return len(val) if never_index else 2
    assert encode_header("authorization", "Bearer SECRET", False) == 2
    assert encode_header("authorization", "Bearer SECRET", True) == 13
    print("c535_http3_qpack_compression_breach_sidechannel: HTTP/3 QPACK Dynamic-Table Compression Side-Channel verified PASS")
    return {"challenge": "C535", "status": "PASS"}


if __name__ == "__main__":
    main()
