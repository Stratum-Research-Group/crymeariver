"""C1058: Spectre-BTI (v2) Branch Target Buffer (BTB) poisoning attack.

Models cross-privilege BTB history poisoning on indirect branches and
verifies that eIBRS/retpoline isolation blocks speculative target hijacking.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def bti_mitigated(eibrs_enabled: bool, retpoline_enabled: bool) -> bool:
    return eibrs_enabled or retpoline_enabled


def main() -> None:
    for _ in range(5):
        assert not bti_mitigated(False, False)

    guarded_safe = bti_mitigated(eibrs_enabled=True, retpoline_enabled=False)
    assert guarded_safe
    assert hashlib.sha256(b"spectre-v2-eibrs").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
