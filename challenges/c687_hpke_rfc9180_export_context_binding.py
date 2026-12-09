#!/usr/bin/env python3
"""
C687: RFC 9180 HPKE Key-Export Context Domain Separation
========================================================
HPKE `Context.Export(exporter_context, L)` derives application keys from the
exporter_secret. Omitting distinct `exporter_context` strings causes silent
cross-protocol key reuse across independent sub-protocols.
"""

KIND = "model"
import hashlib
import hmac


def hpke_export(exporter_secret: bytes, ctx: bytes, length: int = 32) -> bytes:
    return hmac.new(exporter_secret, b"HPKE-v1|sec|" + ctx, hashlib.sha256).digest()[:length]


def main():
    sec = b"hpke-exporter-secret-32bytes!!!!"
    k_vuln_a = hpke_export(sec, b"")
    k_vuln_b = hpke_export(sec, b"")
    assert k_vuln_a == k_vuln_b  # Cross-protocol collision without context!

    k_tls = hpke_export(sec, b"app/tls-channel-binding")
    k_auth = hpke_export(sec, b"app/oauth-token-key")
    assert k_tls != k_auth
    print("c687_hpke_rfc9180_export_context_binding: empty context collided keys; domain-separated exporter_context isolates PASS")
    return {"challenge": "C687", "status": "PASS"}


if __name__ == "__main__":
    main()
