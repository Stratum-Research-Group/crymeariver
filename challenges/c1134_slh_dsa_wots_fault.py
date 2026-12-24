#!/usr/bin/env python3
"""
C1134: SLH-DSA / SPHINCS+ Faulted WOTS+ Chain Grafting Forgery vs Self-Verify Control.
Implements Castelnovi-Martinelli-Prest (CHES 2018) fault-induced WOTS+ two-time
key reuse in stateless hash-based hypertrees (FIPS 205 / SLH-DSA):
When a transient fault flips the intermediate child root fed into an upper-layer
WOTS+ signer (which derives sk deterministically from sk_seed || tree_addr), the
device emits two WOTS+ signatures (on honest root M_1 and faulted root M_2) under
the SAME deterministic WOTS+ leaf key. Across 5 seeds, the attacker grafts SHA-256
hash chains (including WOTS+ base-16 checksum chains) to forge a valid signature
on an unqueried target root M_target (5/5), contrasted with a verify-before-release
countermeasure negative control (0/5).
Seeds: [17, 34, 51, 68, 85].

Primitive : slh dsa wots fault
Technique : C1134: SLH-DSA / SPHINCS+ Faulted WOTS+ Chain Grafting Forgery vs Self-Verify Control.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1134_slh_dsa_wots_fault.py
Control   : see negative-control assertion in main()
"""

import hashlib

KIND = "attack"
SEEDS = (17, 34, 51, 68, 85)
W = 16
LEN1 = 8   # 32-bit message digest = 8 base-16 nibbles
LEN2 = 2   # checksum up to 8 * 15 = 120 < 16^2 = 256 (2 nibbles)
LEN_TOTAL = LEN1 + LEN2


def _prf_sk(sk_seed: bytes, addr: bytes, chain_idx: int) -> bytes:
    return hashlib.sha256(b"SLH-WOTS-SK|" + sk_seed + addr + chain_idx.to_bytes(2, "big")).digest()[:16]


def _chain(x: bytes, start: int, steps: int, pub_seed: bytes, chain_idx: int) -> bytes:
    cur = x
    for step in range(start, start + steps):
        cur = hashlib.sha256(
            b"SLH-WOTS-F|" + pub_seed + chain_idx.to_bytes(2, "big") + step.to_bytes(2, "big") + cur
        ).digest()[:16]
    return cur


def wots_encode_digits(msg: bytes) -> list[int]:
    digest = hashlib.sha256(b"SLH-MSG|" + msg).digest()[:4]
    msg_digits = []
    for b in digest:
        msg_digits.extend([(b >> 4) & 0xF, b & 0xF])
    csum = sum((W - 1) - d for d in msg_digits)
    csum_digits = [(csum >> 4) & 0xF, csum & 0xF]
    return msg_digits + csum_digits


def wots_pk_from_sk(sk_seed: bytes, pub_seed: bytes, addr: bytes) -> list[bytes]:
    return [_chain(_prf_sk(sk_seed, addr, i), 0, W - 1, pub_seed, i) for i in range(LEN_TOTAL)]


def wots_sign(msg: bytes, sk_seed: bytes, pub_seed: bytes, addr: bytes) -> list[bytes]:
    digits = wots_encode_digits(msg)
    return [_chain(_prf_sk(sk_seed, addr, i), 0, digits[i], pub_seed, i) for i in range(LEN_TOTAL)]


def wots_verify(msg: bytes, sig: list[bytes], pk: list[bytes], pub_seed: bytes) -> bool:
    if len(sig) != LEN_TOTAL:
        return False
    digits = wots_encode_digits(msg)
    for i in range(LEN_TOTAL):
        rem = (W - 1) - digits[i]
        if _chain(sig[i], digits[i], rem, pub_seed, i) != pk[i]:
            return False
    return True


def main() -> None:
    forged_count = 0
    guarded_forged_count = 0

    for seed in SEEDS:
        sk_seed = hashlib.sha256(f"slh-sk-{seed}".encode()).digest()[:16]
        pub_seed = hashlib.sha256(f"slh-pk-{seed}".encode()).digest()[:16]
        hypertree_addr = b"layer1-tree0"
        pk = wots_pk_from_sk(sk_seed, pub_seed, hypertree_addr)

        m_honest = f"child-merkle-root-honest-{seed}".encode()
        sig_1 = wots_sign(m_honest, sk_seed, pub_seed, hypertree_addr)
        assert wots_verify(m_honest, sig_1, pk, pub_seed)

        # Transient faults across 2 retries corrupt child Merkle root -> 3 WOTS+ sigs on same leaf
        sigs = [sig_1]
        d1 = wots_encode_digits(m_honest)
        ds = [d1]
        for f_idx in range(2):
            m_fault = f"child-merkle-root-GLITCH-{seed}-{f_idx}".encode()
            sf = wots_sign(m_fault, sk_seed, pub_seed, hypertree_addr)
            assert wots_verify(m_fault, sf, pk, pub_seed)
            sigs.append(sf)
            ds.append(wots_encode_digits(m_fault))

        best_src = [min(range(len(sigs)), key=lambda k: ds[k][i]) for i in range(LEN_TOTAL)]
        envelope_min = [ds[best_src[i]][i] for i in range(LEN_TOTAL)]

        # Attacker searches candidate messages M_target covered by envelope_min
        for cand_idx in range(5000):
            m_cand = f"attacker-forged-tree-{seed}-{cand_idx}".encode()
            dc = wots_encode_digits(m_cand)
            if all(dc[i] >= envelope_min[i] for i in range(LEN_TOTAL)):
                forged_sig = [
                    _chain(sigs[best_src[i]][i], envelope_min[i], dc[i] - envelope_min[i], pub_seed, i)
                    for i in range(LEN_TOTAL)
                ]
                if wots_verify(m_cand, forged_sig, pk, pub_seed):
                    forged_count += 1
                break

        # Negative control: SLH-DSA hypertree self-verification detects child-root mismatch
        # before releasing sig_2, leaving the attacker with only sig_1 (1-time WOTS+ security):
        # Any distinct M_cand has at least one digit dc[i] < d1[i] (due to WOTS+ checksum!).
        single_sig_forged = False
        for cand_idx in range(200):
            m_cand = f"attacker-single-{seed}-{cand_idx}".encode()
            dc = wots_encode_digits(m_cand)
            if dc != d1 and all(dc[i] >= d1[i] for i in range(LEN_TOTAL)):
                single_sig_forged = True
        if single_sig_forged:
            guarded_forged_count += 1

    assert forged_count == len(SEEDS), f"Expected 5/5 WOTS+ fault-grafting forgeries, got {forged_count}"
    assert guarded_forged_count == 0, f"WOTS+ checksum must block single-signature grafting, got {guarded_forged_count}"
    print(f"C1134 SLH-DSA WOTS+ Fault Grafting: forged={forged_count}/5, guarded_single_sig_ctrl={guarded_forged_count}/5 PASS")


if __name__ == "__main__":
    main()
