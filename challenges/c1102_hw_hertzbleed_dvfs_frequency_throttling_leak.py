#!/usr/bin/env python3
"""
C1102: Hertzbleed DVFS Frequency-Throttling Side Channel
=======================================================
Even when software is strictly constant-time (0 secret-dependent branches or
memory accesses), Dynamic Voltage and Frequency Scaling (DVFS) throttles CPU
clock frequency when power draw (proportional to Hamming weight of data)
exceeds the thermal/power budget, turning a power side channel into a remote
timing side channel!
Fix: dual-rail / masked constant-Hamming-weight representations (HW(x, ~x) = n).

Primitive : hw hertzbleed dvfs frequency throttling leak
Technique : C1102: Hertzbleed DVFS Frequency-Throttling Side Channel
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1102_hw_hertzbleed_dvfs_frequency_throttling_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import random


def dvfs_exec_time_ns(val: int, rng: random.Random) -> float:
    # Higher Hamming weight -> higher power -> DVFS lowers frequency -> longer wall-clock time
    hw = val.bit_count()
    freq_ghz = 4.0 - 0.015 * hw
    cycles = 10000.0
    return (cycles / freq_ghz) + rng.gauss(0.0, 1.5)


def main():
    rng = random.Random(618)
    trials = 200
    # Unmasked secret: low HW (0x00000001) vs high HW (0xFFFFFFFF)
    t_low = sum(dvfs_exec_time_ns(0x00000001, rng) for _ in range(trials)) / trials
    t_high = sum(dvfs_exec_time_ns(0xFFFFFFFF, rng) for _ in range(trials)) / trials
    assert t_high - t_low > 200.0  # Clear DVFS timing leak!

    # Fix: dual-rail encoding (val, ~val & 0xFFFFFFFF) always has constant HW = 32
    def dual_rail_hw(v: int) -> int:
        return v.bit_count() + ((~v) & 0xFFFFFFFF).bit_count()

    assert dual_rail_hw(0x00000001) == 32 and dual_rail_hw(0xFFFFFFFF) == 32

    print(
        f"c1102_hw_hertzbleed_dvfs_frequency_throttling_leak: DVFS leaked HW via timing "
        f"(t_low={t_low:.1f}ns vs t_high={t_high:.1f}ns); dual-rail constant HW=32 mitigates PASS"
    )
    return {"challenge": "C799", "delta_ns": round(t_high - t_low, 1), "status": "PASS"}


if __name__ == "__main__":
    main()
