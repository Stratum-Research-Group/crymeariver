#!/usr/bin/env python3
"""
C795 [MODEL]: SSH Post-Quantum Hybrid (`sntrup761x25519-sha512`) Policy Guard.
Verifies that PQ-hybrid SSH key-exchange policy rejects classical-only downgrade.
"""

KIND = "model"
PQ_SSH_KEX = {"sntrup761x25519-sha512@openssh.com", "mlkem768x25519-sha256"}


def accept_ssh_kex(negotiated_kex: str, require_pq: bool = True) -> bool:
    return (negotiated_kex in PQ_SSH_KEX) if require_pq else bool(negotiated_kex)


def main() -> None:
    assert accept_ssh_kex("sntrup761x25519-sha512@openssh.com")
    assert not accept_ssh_kex("curve25519-sha256")
    print("C795 SSH PQ-Hybrid KEX Policy Guard: verified PASS")


if __name__ == "__main__":
    main()
