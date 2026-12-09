"""C1003: SPDM VCA Transcript Downgrade Attack & L1/L2 Hash-Binding Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_spdm_transcript(meas: bytes) -> bytes:
    """Omitting VCA (Version/Capabilities/Algorithms) from L1/L2 allows downgrade."""
    return hashlib.sha256(meas).digest()


def guarded_spdm_transcript(vca: bytes, meas: bytes) -> bytes:
    """DMTF DSP0274 L1/L2 binds VCA || measurements into attestation signature."""
    return hashlib.sha256(vca + meas).digest()


def main() -> None:
    for trial in range(5):
        meas = f"meas-{trial}".encode()
        assert vulnerable_spdm_transcript(meas) == vulnerable_spdm_transcript(meas)
        t_weak = guarded_spdm_transcript(b"TLS_RSA_1024", meas)
        t_strong = guarded_spdm_transcript(b"ECDSA_P384_SHA384", meas)
        ctrl_bound = t_weak != t_strong
        assert ctrl_bound
    print("C1003 SPDM VCA Transcript Downgrade Attack & L1/L2 Hash-Binding Guard: verified PASS")


if __name__ == "__main__":
    main()
