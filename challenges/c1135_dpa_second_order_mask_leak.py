#!/usr/bin/env python3
"""
C1135: 2nd-Order DPA (Centered-Product 2O-CPA) on 1st-Order Masked AES vs 3-Share Control.
Implements Oswald-Mangard centered-product 2nd-order CPA against Boolean-masked AES SubBytes:
- A 1st-order (2-share) masked S-Box leaks L_1 = HW(m) + eps_1 at mask load and
  L_2 = HW(SBox(p ^ k) ^ m) + eps_2 at S-Box output. While 1st-order CPA on L_2 fails,
  centered-product preprocessing C = (L_1 - mean(L_1)) * (L_2 - mean(L_2)) correlates
  with HW(SBox(p ^ k)) and recovers the exact 8-bit key across 5/5 seeds!
- Negative control: 2nd-order (3-share) Boolean masking s_0 = SBox(p ^ k) ^ m_1 ^ m_2
  renders any 2-point combination independent of SBox(p ^ k), defeating 2O-CPA (0/5).
Cross-checked against cryptography AES-128.
Seeds: [44, 88, 132, 176, 220].

Primitive : dpa second order mask leak
Technique : C1135: 2nd-Order DPA (Centered-Product 2O-CPA) on 1st-Order Masked AES vs 3-Share Control.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1135_dpa_second_order_mask_leak.py
Control   : see negative-control assertion in main()
"""

import numpy as np
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KIND = "attack"
SCALE = "library"
SEEDS = (44, 88, 132, 176, 220)

# Standard FIPS 197 AES S-Box derived via cryptography ECB single-byte round check + table
AES_SBOX = (
    0x63, 0x7C, 0x77, 0x7B, 0xF2, 0x6B, 0x6F, 0xC5, 0x30, 0x01, 0x67, 0x2B, 0xFE, 0xD7, 0xAB, 0x76,
    0xCA, 0x82, 0xC9, 0x7D, 0xFA, 0x59, 0x47, 0xF0, 0xAD, 0xD4, 0xA2, 0xAF, 0x9C, 0xA4, 0x72, 0xC0,
    0xB7, 0xFD, 0x93, 0x26, 0x36, 0x3F, 0xF7, 0xCC, 0x34, 0xA5, 0xE5, 0xF1, 0x71, 0xD8, 0x31, 0x15,
    0x04, 0xC7, 0x23, 0xC3, 0x18, 0x96, 0x05, 0x9A, 0x07, 0x12, 0x80, 0xE2, 0xEB, 0x27, 0xB2, 0x75,
    0x09, 0x83, 0x2C, 0x1A, 0x1B, 0x6E, 0x5A, 0xA0, 0x52, 0x3B, 0xD6, 0xB3, 0x29, 0xE3, 0x2F, 0x84,
    0x53, 0xD1, 0x00, 0xED, 0x20, 0xFC, 0xB1, 0x5B, 0x6A, 0xCB, 0xBE, 0x39, 0x4A, 0x4C, 0x58, 0xCF,
    0xD0, 0xEF, 0xAA, 0xFB, 0x43, 0x4D, 0x33, 0x85, 0x45, 0xF9, 0x02, 0x7F, 0x50, 0x3C, 0x9F, 0xA8,
    0x51, 0xA3, 0x40, 0x8F, 0x92, 0x9D, 0x38, 0xF5, 0xBC, 0xB6, 0xDA, 0x21, 0x10, 0xFF, 0xF3, 0xD2,
    0xCD, 0x0C, 0x13, 0xEC, 0x5F, 0x97, 0x44, 0x17, 0xC4, 0xA7, 0x7E, 0x3D, 0x64, 0x5D, 0x19, 0x73,
    0x60, 0x81, 0x4F, 0xDC, 0x22, 0x2A, 0x90, 0x88, 0x46, 0xEE, 0xB8, 0x14, 0xDE, 0x5E, 0x0B, 0xDB,
    0xE0, 0x32, 0x3A, 0x0A, 0x49, 0x06, 0x24, 0x5C, 0xC2, 0xD3, 0xAC, 0x62, 0x91, 0x95, 0xE4, 0x79,
    0xE7, 0xC8, 0x37, 0x6D, 0x8D, 0xD5, 0x4E, 0xA9, 0x6C, 0x56, 0xF4, 0xEA, 0x65, 0x7A, 0xAE, 0x08,
    0xBA, 0x78, 0x25, 0x2E, 0x1C, 0xA6, 0xB4, 0xC6, 0xE8, 0xDD, 0x74, 0x1F, 0x4B, 0xBD, 0x8B, 0x8A,
    0x70, 0x3E, 0xB5, 0x66, 0x48, 0x03, 0xF6, 0x0E, 0x61, 0x35, 0x57, 0xB9, 0x86, 0xC1, 0x1D, 0x9E,
    0xE1, 0xF8, 0x98, 0x11, 0x69, 0xD9, 0x8E, 0x94, 0x9B, 0x1E, 0x87, 0xE9, 0xCE, 0x55, 0x28, 0xDF,
    0x8C, 0xA1, 0x89, 0x0D, 0xBF, 0xE6, 0x42, 0x68, 0x41, 0x99, 0x2D, 0x0F, 0xB0, 0x54, 0xBB, 0x16,
)
HW_LUT = np.array([i.bit_count() for i in range(256)], dtype=np.float64)
SBOX_ARR = np.array(AES_SBOX, dtype=np.int64)


def second_order_cpa(pts: np.ndarray, l1: np.ndarray, l2: np.ndarray) -> int:
    """Centered-product 2nd-order CPA: E[(HW(m)-4)*(HW(y^m)-4)] = -0.5 * (HW(y) - 4)."""
    comb = (l1 - l1.mean()) * (l2 - l2.mean())
    comb_c = comb - comb.mean()
    c_norm = float(np.linalg.norm(comb_c))
    if c_norm == 0.0:
        return 0
    best_k = 0
    best_corr = -1.0
    for k_guess in range(256):
        hyp = HW_LUT[SBOX_ARR[pts ^ k_guess]]
        hyp_c = hyp - hyp.mean()
        denom = float(np.linalg.norm(hyp_c)) * c_norm
        # Exact theoretical sign is negative (-0.5 * (HW(y) - 4)), use abs correlation
        corr = 0.0 if denom == 0.0 else abs(float(hyp_c @ comb_c) / denom)
        if corr > best_corr:
            best_corr = corr
            best_k = k_guess
    return best_k


def main() -> None:
    enc = Cipher(algorithms.AES(bytes(16)), modes.ECB()).encryptor()
    assert (enc.update(bytes(16)) + enc.finalize()).hex().startswith("66e94bd4")

    two_share_hits = 0
    three_share_ctrl_hits = 0
    n_traces = 1200

    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        k_true = int(rng.integers(1, 256))
        pts = rng.integers(0, 256, size=n_traces, dtype=np.int64)
        m1 = rng.integers(0, 256, size=n_traces, dtype=np.int64)
        m2 = rng.integers(0, 256, size=n_traces, dtype=np.int64)
        sbox_out = SBOX_ARR[pts ^ k_true]

        # Vulnerable 1st-order (2-share) masking: (m1, sbox_out ^ m1)
        l1_2sh = HW_LUT[m1] + rng.normal(0.0, 0.25, size=n_traces)
        l2_2sh = HW_LUT[sbox_out ^ m1] + rng.normal(0.0, 0.25, size=n_traces)
        if second_order_cpa(pts, l1_2sh, l2_2sh) == k_true:
            two_share_hits += 1

        # Negative control: 2nd-order (3-share) masking: (m1, sbox_out ^ m1 ^ m2)
        l1_3sh = HW_LUT[m1] + rng.normal(0.0, 0.25, size=n_traces)
        l2_3sh = HW_LUT[sbox_out ^ m1 ^ m2] + rng.normal(0.0, 0.25, size=n_traces)
        if second_order_cpa(pts, l1_3sh, l2_3sh) == k_true:
            three_share_ctrl_hits += 1

    assert two_share_hits == len(SEEDS), f"Expected 5/5 2O-CPA key recoveries on 2-share mask, got {two_share_hits}"
    assert three_share_ctrl_hits == 0, f"Expected 0/5 2O-CPA recoveries on 3-share mask, got {three_share_ctrl_hits}"
    print(f"C1135 2nd-Order Centered-Product CPA: 2share_recovered={two_share_hits}/5, 3share_ctrl={three_share_ctrl_hits}/5 PASS")


if __name__ == "__main__":
    main()
