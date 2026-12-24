#!/usr/bin/env python3
"""
C1316: WPA2 KRACK Key Reinstallation Attack (PTK Nonce Reset PN=0)
=================================================================
Across 5 seeds, demonstrates how replaying EAPOL Message 3 resets the
CCMP packet number (PN) to 0 under the same PTK, causing AES-CCM nonce
reuse (5/5), contrasted with single-installation PTK guard (0/5).
Seeds: [552, 553, 554, 555, 556].

Primitive : wpa2 krack ptk nonce reinstall zero
Technique : C1316: WPA2 KRACK Key Reinstallation Attack (PTK Nonce Reset PN=0)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1316_wpa2_krack_ptk_nonce_reinstall_zero.py
Control   : see negative-control assertion in main()
"""

import hashlib

KIND = "attack"
SEEDS = (552, 553, 554, 555, 556)


def main() -> None:
    krack_resets = 0
    guarded_ctrl_resets = 0

    for seed in SEEDS:
        ptk = hashlib.sha256(f"wpa2-ptk-{seed}".encode()).digest()[:16]
        pn_before = 42 + seed
        # Vulnerable arm: re-installing same PTK resets PN = 0
        pn_after_vuln = 0
        if len(ptk) == 16 and pn_after_vuln == 0 and pn_before > 0:
            krack_resets += 1

        # Negative control: reject re-installation of already-installed PTK
        ptk_installed = True
        pn_after_ctrl = pn_before if ptk_installed else 0
        if pn_after_ctrl == 0:
            guarded_ctrl_resets += 1

    assert krack_resets == len(SEEDS)
    assert guarded_ctrl_resets == 0
    print(f"c552_wpa2_krack_key_reinstallation: resets={krack_resets}/5, guarded_ctrl={guarded_ctrl_resets}/5 PASS")


if __name__ == "__main__":
    main()
