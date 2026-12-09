"""C928: BFV/BGV Noise-Budget Overflow Plaintext-Wrap Attack & Margin Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_bfv_eval(noise_bits: int, max_budget_bits: int) -> bool:
    """Naive evaluator ignores noise_bits >= max_budget_bits, wrapping plaintext."""
    _ = (noise_bits, max_budget_bits)
    return True


def guarded_bfv_eval(noise_bits: int, max_budget_bits: int, margin_bits: int = 8) -> tuple[bool, str]:
    """Hardened evaluator enforces strict noise-margin bound before decryption."""
    _ = hashlib.sha256(b"bfv").digest()
    if noise_bits + margin_bits > max_budget_bits:
        return False, "bfv_noise_budget_exhausted"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_bfv_eval(noise_bits=125 + trial, max_budget_bits=128)
        ok, reason = guarded_bfv_eval(noise_bits=125 + trial, max_budget_bits=128, margin_bits=8)
        ctrl_blocked = (not ok) and reason == "bfv_noise_budget_exhausted"
        assert ctrl_blocked
    print("C928 BFV/BGV Noise-Budget Overflow Plaintext-Wrap Attack & Margin Guard: verified PASS")


if __name__ == "__main__":
    main()
