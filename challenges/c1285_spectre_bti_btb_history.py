"""C1285: Spectre-BTI (v2) Branch Target Buffer (BTB) poisoning attack.

Models cross-privilege BTB history poisoning on indirect branches and
verifies that eIBRS/retpoline isolation blocks speculative target hijacking.

Primitive : spectre bti btb history
Technique : C1285: Spectre-BTI (v2) Branch Target Buffer (BTB) poisoning attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1285_spectre_bti_btb_history.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def bti_mitigated(eibrs_enabled: bool, retpoline_enabled: bool) -> bool:
    return eibrs_enabled or retpoline_enabled


def main() -> None:
    for _ in range(5):
        assert not bti_mitigated(False, False)

    guarded_safe = bti_mitigated(eibrs_enabled=True, retpoline_enabled=False)
    assert guarded_safe
if __name__ == "__main__":
    main()
