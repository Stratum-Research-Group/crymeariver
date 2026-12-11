#!/usr/bin/env python3
"""
C695: HPKE (RFC 9180) Unbound Exporter Context Cross-Protocol Replay
====================================================================
Vulnerable behavior:
  RFC 9180 HPKE provides `Context.Export(exporter_context, L)` to derive
  application subkeys from the shared `exporter_secret`. When two distinct
  sub-protocols (e.g., control-plane auth and media encryption) both call
  `Export(b"", 32)` with an empty/shared `exporter_context`, they derive
  the exact same symmetric key, allowing cross-protocol ciphertext replay.

Fix:
  Require non-empty, globally unique, domain-separated `exporter_context`
  labels for every `HPKE.Export()` call.
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def hpke_export_vulnerable(exporter_secret: bytes, exporter_context: bytes, length: int = 32) -> bytes:
    return hmac.new(exporter_secret, b"HPKE-v1|sec|" + exporter_context, hashlib.sha256).digest()[:length]


def hpke_export_fixed(exporter_secret: bytes, exporter_context: bytes, length: int = 32) -> bytes:
    if not exporter_context or len(exporter_context) < 8:
        raise ValueError("HPKE exporter_context must be a non-empty domain-separated label")
    return hmac.new(exporter_secret, b"HPKE-v1|sec|" + exporter_context, hashlib.sha256).digest()[:length]


def main():
    rng = seeded_rng(424)
    exporter_secret = rng.randbytes(32)

    # Vulnerable: both sub-protocols pass empty exporter_context -> identical key!
    k_control = hpke_export_vulnerable(exporter_secret, b"")
    k_media = hpke_export_vulnerable(exporter_secret, b"")
    assert k_control == k_media

    # Fix: reject empty context and enforce distinct domain-separated labels
    empty_rejected = False
    try:
        hpke_export_fixed(exporter_secret, b"")
    except ValueError:
        empty_rejected = True
    assert empty_rejected

    kf_control = hpke_export_fixed(exporter_secret, b"app-v1/control-plane")
    kf_media = hpke_export_fixed(exporter_secret, b"app-v1/media-channel")
    assert kf_control != kf_media

    print("c695_hpke_export_empty_context_cross_protocol: empty exporter_context collided keys across sub-protocols, domain-separated fix isolates PASS")
    return {"vuln_collision": True, "fixed_isolated": True}


if __name__ == "__main__":
    main()
