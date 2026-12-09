#!/usr/bin/env python3
"""
C431: SSH Terrapin (CVE-2023-48795) Sequence-Number Prefix Truncation
=====================================================================
Vulnerable behavior:
  In the SSH Binary Packet Protocol prior to `strict kex`, packet sequence
  numbers increment monotonically from `0` across `NEWKEYS` without
  resetting, and `SSH_MSG_IGNORE` is allowed during initial KEX. An active
  MitM injects one `SSH_MSG_IGNORE` before `NEWKEYS` (advancing the peer's
  receive seqno by +1) and drops the first encrypted `SSH_MSG_EXT_INFO`
  packet after `NEWKEYS` (advancing the sender's seqno by +1). Both sides'
  sequence numbers remain perfectly aligned, silently stripping `EXT_INFO`
  (which negotiates `server-sig-algs` / RSA-SHA2 protections).

Fix:
  Enforce `kex-strict-c-v00@openssh.com`: reject any extraneous message
  (`SSH_MSG_IGNORE` / `SSH_MSG_DEBUG`) prior to initial `NEWKEYS` and
  reset sequence numbers to `0` at `NEWKEYS`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def run_ssh_handshake(strict_kex: bool, mitm_terrapin: bool) -> tuple[bool, bool]:
    """Returns (handshake_ok, ext_info_received)."""
    server_tx = ["KEXINIT", "KEXDH_REPLY", "NEWKEYS", "EXT_INFO", "APP_DATA"]
    client_rx_seq = 0
    server_tx_seq = 0
    in_kex = True
    ext_info_received = False

    # Build wire stream
    wire = []
    for pkt in server_tx:
        if mitm_terrapin and pkt == "NEWKEYS":
            wire.append(("IGNORE", None))  # MitM injects unauthenticated IGNORE before NEWKEYS
        if mitm_terrapin and pkt == "EXT_INFO":
            server_tx_seq += 1  # Server sent EXT_INFO, MitM drops it!
            continue
        wire.append((pkt, server_tx_seq))
        server_tx_seq += 1
        if strict_kex and pkt == "NEWKEYS":
            server_tx_seq = 0

    # Client processes wire stream
    for pkt, expected_mac_seq in wire:
        if strict_kex and in_kex and pkt in ("IGNORE", "DEBUG"):
            return False, False  # Strict KEX aborts immediately!
        if not in_kex and expected_mac_seq != client_rx_seq:
            return False, False  # AEAD/MAC sequence-number mismatch!
        if pkt == "EXT_INFO":
            ext_info_received = True
        client_rx_seq += 1
        if pkt == "NEWKEYS":
            in_kex = False
            if strict_kex:
                client_rx_seq = 0

    return True, ext_info_received


def main():
    # Normal handshake without MitM delivers EXT_INFO
    ok_norm, ext_norm = run_ssh_handshake(strict_kex=False, mitm_terrapin=False)
    assert ok_norm and ext_norm

    # Vulnerable: Terrapin MitM silently strips EXT_INFO while keeping handshake OK!
    ok_vuln, ext_vuln = run_ssh_handshake(strict_kex=False, mitm_terrapin=True)
    assert ok_vuln and not ext_vuln, "Terrapin must silently strip EXT_INFO without strict_kex"

    # Fixed: strict_kex aborts handshake immediately on pre-NEWKEYS IGNORE
    ok_fix, ext_fix = run_ssh_handshake(strict_kex=True, mitm_terrapin=True)
    assert not ok_fix and not ext_fix

    print("c431_ssh_terrapin_prefix_truncation_cve_2023_48795: Terrapin silently stripped EXT_INFO with aligned seqnos, strict_kex fix aborts PASS")
    return {"terrapin_stripped_vuln": True, "strict_kex_aborted": True}


if __name__ == "__main__":
    main()
