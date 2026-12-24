"""C1256: HLS #EXT-X-KEY URI SSRF attack and scheme/host guard.

Models an HLS playlist #EXT-X-KEY URI pointing to link-local metadata
(169.254.169.254), and verifies that an HTTPS + non-link-local guard rejects it.

Primitive : hls ext x key ssrf
Technique : C1256: HLS #EXT-X-KEY URI SSRF attack and scheme/host guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1256_hls_ext_x_key_ssrf.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def hls_key_uri_allowed(uri: str) -> bool:
    if not uri.startswith("https://"):
        return False
    if "169.254." in uri or "127.0.0.1" in uri:
        return False
    return True


def main() -> None:
    evil_uri = "http://169.254.169.254/latest/meta-data/"
    for _ in range(5):
        assert not hls_key_uri_allowed(evil_uri)

    guarded_good = hls_key_uri_allowed("https://cdn.example.com/key.bin")
    assert guarded_good
    assert hashlib.sha256(evil_uri.encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
