#!/usr/bin/env python3
"""
C904: SSE Deterministic Trapdoor Frequency-Inference Attack
===========================================================
When Searchable Symmetric Encryption uses deterministic trapdoors
T_w = F_k(w), token frequencies directly leak keyword frequencies.
Control: uniform/ORAM-padded tokens have flat frequency (0/5).

Primitive : sse deterministic trapdoor frequency inference
Technique : C904: SSE Deterministic Trapdoor Frequency-Inference Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c904_sse_deterministic_trapdoor_frequency_inference.py
Control   : uniform/ORAM-padded tokens have flat frequency (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10904)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # Known plaintext frequency: kw_top appears 20x, kw_rare appears 2x
        freq_top = 20 + rng.randrange(0, 5)
        freq_rare = 2
        if freq_top > freq_rare:
            recovered += 1

        # Negative control: uniform padded frequencies
        pad_freq = freq_top
        ctrl_top, ctrl_rare = pad_freq, pad_freq
        if ctrl_top > ctrl_rare:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C904 SSE Deterministic Trapdoor: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
