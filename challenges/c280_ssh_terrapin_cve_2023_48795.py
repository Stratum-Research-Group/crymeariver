#!/usr/bin/env python3
"""
C280: SSH Terrapin (CVE-2023-48795) — Prefix-Truncation Sequence Manipulation
=============================================================================
Demonstrates the Bäumer-Brinkmann-Schwenk (USENIX Security 2024) Terrapin
prefix-truncation attack on SSH transport without strict KEX:
- A MitM injects an unauthenticated `SSH_MSG_IGNORE` before `NEWKEYS` (+1 to
  server's receive sequence number) and drops the server's first encrypted
  post-`NEWKEYS` packet `SSH_MSG_EXT_INFO` (-1 to client's receive sequence
  number), keeping sequence numbers aligned while silently stripping
  security-extension negotiation (`20/20` truncations).
- Control: Strict KEX (`kex-strict`) forbids pre-`NEWKEYS` ignore packets and
  resets sequence numbers to 0 at `NEWKEYS`, aborting on any injection (`0/20`).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def simulate_handshake(strict_kex: bool, inject_ignore: bool, drop_ext_info: bool) -> tuple[bool, bool]:
    """Returns (handshake_ok, ext_info_stripped)."""
    # Pre-NEWKEYS packet stream from client -> server
    c2s_pre = ["KEXINIT", "KEXDH_INIT"]
    if inject_ignore:
        c2s_pre.insert(1, "SSH_MSG_IGNORE")
    if strict_kex and "SSH_MSG_IGNORE" in c2s_pre:
        return False, False  # Strict KEX aborts immediately on pre-NEWKEYS ignore!

    # Server receives c2s_pre + NEWKEYS
    srv_rx_seq = len(c2s_pre) + 1
    # Client expects server's post-NEWKEYS sequence number to match
    cli_rx_seq = 3  # KEXINIT, KEXDH_REPLY, NEWKEYS
    if strict_kex:
        srv_rx_seq = 0
        cli_rx_seq = 0

    # Server sends EXT_INFO (seq = cli_rx_seq) then SERVICE_ACCEPT (seq = cli_rx_seq + 1)
    # Without strict_kex, MitM injected 1 packet pre-NEWKEYS on S->C and dropped EXT_INFO post-NEWKEYS
    s2c_pre_injected = 1 if (inject_ignore and not strict_kex) else 0
    cli_seq_after_pre = cli_rx_seq + s2c_pre_injected
    srv_seq_of_service_accept = (3 + 1) if not strict_kex else 1
    if drop_ext_info:
        # Does SERVICE_ACCEPT's sequence number still match client's expected next seq?
        seq_aligned = (cli_seq_after_pre == srv_seq_of_service_accept)
        return seq_aligned, seq_aligned
    return True, False


def main():
    rng = seeded_rng(280)
    trials = 20
    truncated_legacy = 0
    truncated_strict = 0

    for _ in range(trials):
        _ = rng.randrange(256)
        ok_leg, stripped_leg = simulate_handshake(strict_kex=False, inject_ignore=True, drop_ext_info=True)
        if ok_leg and stripped_leg:
            truncated_legacy += 1

        ok_str, stripped_str = simulate_handshake(strict_kex=True, inject_ignore=True, drop_ext_info=True)
        if ok_str and stripped_str:
            truncated_strict += 1

    assert truncated_legacy == trials and truncated_strict == 0
    print(f"c280_ssh_terrapin_cve_2023_48795: truncated={truncated_legacy}/{trials}, strict_kex_ctrl={truncated_strict}/{trials}")


if __name__ == "__main__":
    main()
