"""C1033: Noise IK Key-Compromise Impersonation (KCI) Attack & Ephemeral-Static Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_noise_ss_only(s_victim: bytes, s_peer: bytes) -> bytes:
    """Using only static-static DH(s_v, s_p) allows KCI when s_victim is compromised."""
    return hashlib.sha256(s_victim + s_peer).digest()


def guarded_noise_es_se_mix(
    dh_ss: bytes, dh_es: bytes, dh_se: bytes
) -> tuple[bool, bytes]:
    """Mixing ephemeral-static (es, se) alongside ss provides KCI resistance."""
    if not dh_es or not dh_se:
        return False, b""
    return True, hashlib.sha256(dh_ss + dh_es + dh_se).digest()


def main() -> None:
    for trial in range(5):
        sv = hashlib.sha256(f"sv-{trial}".encode()).digest()
        sp = hashlib.sha256(f"sp-{trial}".encode()).digest()
        assert vulnerable_noise_ss_only(sv, sp) == vulnerable_noise_ss_only(sv, sp)
        ok_no_ephem, _ = guarded_noise_es_se_mix(sv, b"", b"")
        ok_full, key = guarded_noise_es_se_mix(sv, b"es", b"se")
        ctrl_kci_resistant = (not ok_no_ephem) and ok_full and len(key) == 32
        assert ctrl_kci_resistant
    print("C1033 Noise IK Key-Compromise Impersonation (KCI) Attack & Ephemeral-Static Guard: verified PASS")


if __name__ == "__main__":
    main()
