#!/usr/bin/env python3
"""
C1218 [MODEL]: Federated Learning Secure-Aggregation Dropout-Mask Threshold Guard.
Verifies minimum surviving-client threshold t before unmasking aggregate updates.
"""

KIND = "model"


def can_unmask_aggregate(surviving_clients: int, threshold_t: int, total_clients: int) -> bool:
    return 0 < threshold_t <= surviving_clients <= total_clients


def main() -> None:
    assert can_unmask_aggregate(surviving_clients=7, threshold_t=5, total_clients=10)
    assert not can_unmask_aggregate(surviving_clients=3, threshold_t=5, total_clients=10)
    print("C1218 FL Secure-Aggregation Dropout Threshold Guard: verified PASS")


if __name__ == "__main__":
    main()
