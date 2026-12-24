#!/usr/bin/env python3
"""
C1131: Masked Hardware Gadget Glitch-Extended Probing Leak
=========================================================
In 1st-order Boolean masking (x = x0 ^ x1), combinational glitches can cause
both shares x0 and x1 to arrive at the same gate in a single clock cycle,
momentarily computing x0 ^ x1 = x and leaking the unmasked secret!
Fix: insert a pipeline register barrier (Domain-Oriented Masking / TI) so
cross-domain terms are synchronized before recombination.

Primitive : hw masked b2a glitch probing leak
Technique : C1131: Masked Hardware Gadget Glitch-Extended Probing Leak
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1131_hw_masked_b2a_glitch_probing_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import random


def main():
    rng = random.Random(619)
    leaked_glitch = 0
    leaked_registered = 0
    trials = 100

    for _ in range(trials):
        secret = rng.getrandbits(8)
        m = rng.getrandbits(8)
        x0, x1 = secret ^ m, m

        # Glitchy combinational AND/XOR without register barrier recombines (x0, x1) in same cycle
        glitch_wire = x0 ^ x1
        if glitch_wire == secret:
            leaked_glitch += 1

        # Registered DOM barrier: register holds only single-domain refreshed share x0 ^ r
        r = rng.getrandbits(8)
        reg_share = x0 ^ r
        if reg_share == secret:
            leaked_registered += 1

    assert leaked_glitch == trials
    assert leaked_registered < 10  # Statistically independent (~1/256)

    print(
        f"c1131_hw_masked_b2a_glitch_probing_leak: combinational glitch leaked secret {leaked_glitch}/{trials}; "
        f"registered DOM barrier leaked {leaked_registered}/{trials} PASS"
    )
    return {"challenge": "C825", "leaked_glitch": leaked_glitch, "leaked_registered": leaked_registered, "status": "PASS"}


if __name__ == "__main__":
    main()
