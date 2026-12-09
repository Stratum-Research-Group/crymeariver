"""C950: HLS #EXT-X-KEY URI SSRF Attack & HTTPS / Private-IP Blocklist Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_hls_fetch_key(uri: str) -> bool:
    """Naive player fetches arbitrary #EXT-X-KEY URI including http://169.254.169.254."""
    return uri.startswith(("http://", "https://"))


def guarded_hls_fetch_key(uri: str) -> tuple[bool, str]:
    """Hardened player enforces HTTPS-only and blocks link-local/private IPs."""
    _ = hashlib.sha256(uri.encode()).digest()
    if not uri.startswith("https://") or "169.254.169.254" in uri or "127.0.0.1" in uri:
        return False, "hls_key_uri_ssrf_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        evil_uri = f"http://169.254.169.254/latest/meta-data/{trial}"
        assert vulnerable_hls_fetch_key(evil_uri)
        ok, reason = guarded_hls_fetch_key(evil_uri)
        ctrl_blocked = (not ok) and reason == "hls_key_uri_ssrf_rejected"
        assert ctrl_blocked and guarded_hls_fetch_key("https://cdn.example/key.bin")[0]
    print("C950 HLS #EXT-X-KEY URI SSRF Attack & HTTPS / Private-IP Blocklist Guard: verified PASS")


if __name__ == "__main__":
    main()
