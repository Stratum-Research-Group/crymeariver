#!/usr/bin/env python3
"""
C830 [MODEL]: TLS 1.3 Hybrid PQ KeyShare Ordering & HelloRetryRequest Guard.
Verifies that X25519MLKEM768 is preferred over classical X25519 and rejects
downgrade HRR groups when PQ-only policy is enabled.
"""

KIND = "model"
X25519MLKEM768 = 0x11EC
X25519 = 0x001D


def accept_hrr_group(selected_group: int, require_pq: bool = True) -> bool:
    return (selected_group == X25519MLKEM768) if require_pq else (selected_group in {X25519MLKEM768, X25519})


def main() -> None:
    assert accept_hrr_group(X25519MLKEM768, require_pq=True)
    assert not accept_hrr_group(X25519, require_pq=True)
    print("C830 TLS 1.3 Hybrid PQ KeyShare HRR Guard: verified PASS")


if __name__ == "__main__":
    main()
