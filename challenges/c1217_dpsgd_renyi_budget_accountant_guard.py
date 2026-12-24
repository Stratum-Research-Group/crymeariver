#!/usr/bin/env python3
"""
C1217 [MODEL]: DP-SGD Renyi Differential Privacy (RDP) Budget Accountant Guard.
Verifies that cumulative privacy-loss epsilon stays within the configured cap.

Primitive : dpsgd renyi budget accountant guard
Technique : C1217 [MODEL]: DP-SGD Renyi Differential Privacy (RDP) Budget Accountant Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1217_dpsgd_renyi_budget_accountant_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


class RDPAccountantGuard:
    def __init__(self, max_eps: float) -> None:
        self.spent_eps = 0.0
        self.max_eps = max_eps

    def step(self, step_eps: float) -> bool:
        if step_eps < 0 or (self.spent_eps + step_eps) > self.max_eps:
            return False
        self.spent_eps += step_eps
        return True


def main() -> None:
    acc = RDPAccountantGuard(max_eps=3.0)
    assert acc.step(1.5)
    assert not acc.step(2.0)
    print("C1217 DP-SGD RDP Privacy-Budget Accountant Guard: verified PASS")


if __name__ == "__main__":
    main()
